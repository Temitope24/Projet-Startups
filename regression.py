
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss

from outils import charger_donnees



df = charger_donnees()
print(df.columns.tolist())

print("Dimensions :", df.shape)
print("\nRépartition des startups :")
print(df["labels"].value_counts())

# 2. Préparation des variables explicatives

# Variables quantitatives
quant = ["log_funding", "relationships"]

# Transformer la variable géographique en variables binaires
dummies_etat = pd.get_dummies(
    df["state_group"],
    prefix="etat",
    dtype=int
)

print("\nColonnes géographiques créées :")
print(dummies_etat.columns.tolist())

# Garder "Autres" comme catégorie géographique de référence
dummies_etat = dummies_etat.drop(columns="etat_Autres")

# Construire la matrice des variables explicatives
X = pd.concat([df[quant], dummies_etat], axis=1)

# Définir la variable cible
y = df["labels"]

print("\nDimensions de X :", X.shape)
print("Dimensions de y :", y.shape)

print("\nAperçu des variables explicatives :")
print(X.head())

# 3. Séparation des données

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Taille de l'ensemble d'entraînement :", X_train.shape)
print("Taille de l'ensemble de test :", X_test.shape)

print("\nRépartition dans l'entraînement :")
print(y_train.value_counts())

print("\nRépartition dans le test :")
print(y_test.value_counts())

# 4. Standardisation des variables quantitatives

scaler = StandardScaler()

# Copies des ensembles de données
X_train_scaled = X_train.copy()
X_test_scaled = X_test.copy()

# Apprendre la standardisation sur l'entraînement
X_train_scaled[quant] = scaler.fit_transform(X_train[quant])

# Appliquer la même transformation au test
X_test_scaled[quant] = scaler.transform(X_test[quant])

print("Moyennes après standardisation :")
print(X_train_scaled[quant].mean())

print("\nÉcarts-types après standardisation (calculés par StandardScaler, ddof=0) :")
print(X_train_scaled[quant].std(ddof=0))
# 5. Entraînement du modèle

modele = LogisticRegression(
    random_state=42,
    max_iter=1000
)

modele.fit(X_train_scaled, y_train)

print("Modèle entraîné avec succès !")
# 6. Prédictions

y_pred = modele.predict(X_test_scaled)

print("Prédictions du modèle :")
print(y_pred)

print("\nValeurs réelles :")
print(y_test.values)
# 7. Évaluation du modèle

accuracy = accuracy_score(y_test, y_pred)
accuracy_reference = y_test.value_counts(normalize=True).max()

probabilites = modele.predict_proba(X_test_scaled)

loss = log_loss(y_test, probabilites)

print("Accuracy :", accuracy)
print("Accuracy de référence (classe majoritaire) :", accuracy_reference)
print("Log Loss :", loss)

# 8. Analyse des coefficients

coefficients = pd.DataFrame({
    "Variable": X.columns,
    "Coefficient": modele.coef_[0]
})

print(coefficients.sort_values(
    by="Coefficient",
    ascending=False
))
print(
    "\nLecture des coefficients : log_funding et relationships sont standardisées. "
    "Leurs coefficients et odds ratios correspondent à une hausse d'un écart-type. "
    "Les coefficients des indicatrices d'État comparent chaque État à la catégorie "
    "de référence Autres."
)

# 9. Analyse des Odds Ratios
coefficients["Odds_Ratio"] = np.exp(coefficients["Coefficient"])

print("\nAnalyse des Odds Ratios :")
print(
    coefficients.sort_values(
        by="Odds_Ratio",
        ascending=False
    ).round(3)
)

from sklearn.metrics import confusion_matrix, classification_report

# 10. Matrice de confusion
matrice = confusion_matrix(y_test, y_pred)

print("\nMatrice de confusion :")
print(matrice)

# 11. Rapport de classification
print("\nRapport de classification :")
print(classification_report(y_test, y_pred))


# 12. Graphiques de synthèse 
dossier_figures = Path(__file__).parent / "figures"
dossier_figures.mkdir(exist_ok=True)

# 12.1 Coefficients du modèle (question 1.1)
noms_variables = {
    "relationships": "relations",
    "log_funding": "log financement",
    "etat_CA": "CA",
    "etat_CO": "CO",
    "etat_IL": "IL",
    "etat_MA": "MA",
    "etat_NY": "NY",
    "etat_PA": "PA",
    "etat_TX": "TX",
    "etat_WA": "WA",
}
coefficients_graphique = coefficients[["Variable", "Coefficient"]].copy()
coefficients_graphique["Libellé"] = coefficients_graphique["Variable"].map(noms_variables)
# barh place la première ligne en bas : le tri croissant affiche les coefficients
# positifs les plus élevés en haut et les négatifs les plus faibles en bas.
coefficients_graphique = coefficients_graphique.sort_values("Coefficient")
couleurs = ["#198754" if valeur > 0 else "#b42318" for valeur in coefficients_graphique["Coefficient"]]

fig, ax = plt.subplots(figsize=(8.5, 5.2))
ax.barh(coefficients_graphique["Libellé"], coefficients_graphique["Coefficient"], color=couleurs)
ax.axvline(0, color="#344054", linewidth=1)
ax.set_title("Coefficients estimés par le modèle logistique")
ax.set_xlabel("Coefficient (échelle des log-chances)")
ax.set_ylabel("")
ax.grid(axis="x", color="#d0d5dd", linewidth=0.7, alpha=0.8)
ax.set_axisbelow(True)
fig.text(
    0.1, 0.015,
    "Variables numériques : effet par écart-type États : comparaison au groupe de référence Autres.",
    fontsize=8.5, color="#667085"
)
fig.subplots_adjust(left=0.2, right=0.98, top=0.9, bottom=0.17)

fig.savefig(dossier_figures / "regression_coefficients.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# Fonction commune aux différents graphiques modifier une variable à la fois, conserver les autres
# caractéristiques observées dans le jeu de test, puis moyenner les prédictions

def probabilite_moyenne(variable, valeur, profils=X_test_scaled):
    profils_modifies = profils.copy()
    position = quant.index(variable)
    profils_modifies[variable] = (valeur - scaler.mean_[position]) / scaler.scale_[position]
    return modele.predict_proba(profils_modifies)[:, 1].mean()


grille_relationships = np.arange(
    int(df["relationships"].min()), int(df["relationships"].max()) + 1
)
probabilites_relationships = [
    probabilite_moyenne("relationships", valeur) for valeur in grille_relationships
]
resume_relationships = (
    df.groupby("relationships")["labels"]
    .agg(taux_observe="mean", effectif="size")
    .reset_index()
)

# 12.2 Version simple : probabilité prédite selon relationships
fig, ax = plt.subplots(figsize=(10, 5.8))
ax.plot(grille_relationships, probabilites_relationships, color="#2563eb", linewidth=2.6)
ax.set_title("Probabilité prédite de rachat selon relationships")
ax.set_xlabel("Nombre de relations (relationships)")
ax.set_ylabel("Probabilité moyenne prédite de rachat")
ax.set_ylim(0, 1)
ax.set_xticks(range(0, int(grille_relationships.max()) + 1, 5))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda valeur, _: f"{valeur:.0%}"))
ax.grid(axis="y", color="#d0d5dd", linewidth=0.7)
ax.set_axisbelow(True)
fig.subplots_adjust(left=0.11, right=0.98, top=0.9, bottom=0.17)

fig.savefig(dossier_figures / "regression_probabilite_relationships.png", dpi=180)
plt.close(fig)

# 12.3 Relation relationships et rachat, comparée aux taux observés et effectifs (question 1.2)

fig, (ax, ax_effectifs) = plt.subplots(
    2, 1, figsize=(11, 7.2), sharex=True,
    gridspec_kw={"height_ratios": [3.1, 1], "hspace": 0.08}
)
ax.plot(grille_relationships, probabilites_relationships, color="#2563eb", linewidth=2.6,
        label="Probabilité prédite par le modèle")
ax.scatter(resume_relationships["relationships"], resume_relationships["taux_observe"],
           s=25, color="#667085", alpha=0.7, label="Taux brut observé", zorder=3)
ax.set_title("Modèle et résultats observés selon relationships")
ax.set_ylabel("Proportion / probabilité de rachat")
ax.set_ylim(0, 1)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda valeur, _: f"{valeur:.0%}"))
ax.grid(axis="y", color="#d0d5dd", linewidth=0.7)
ax.set_axisbelow(True)
ax.legend(frameon=False, loc="lower right")
ax_effectifs.bar(resume_relationships["relationships"], resume_relationships["effectif"],
                 width=0.72, color="#98a2b3")
ax_effectifs.set_ylabel("Effectif")
ax_effectifs.set_xlabel("Nombre de relations (relationships)")
ax_effectifs.set_xlim(-1, grille_relationships.max() + 2)
ax_effectifs.set_xticks(range(0, int(grille_relationships.max()) + 1, 5))
ax_effectifs.grid(axis="y", color="#d0d5dd", linewidth=0.7)
ax_effectifs.set_axisbelow(True)
fig.text(
    0.1, 0.015,
    "Ligne bleue : courbe logistique prévue (linéaire sur les log-odds); points gris : taux bruts; barres : effectifs.",
    fontsize=8.5, color="#667085"
)
fig.subplots_adjust(left=0.11, right=0.98, top=0.92, bottom=0.12, hspace=0.08)

fig.savefig(dossier_figures / "regression_relationships_modele_et_observe.png", dpi=180)
plt.close(fig)

# 12.4 Variante ajoutant les différents niveaux de financement (question 1.2)
financement_test = df.loc[X_test.index, "funding_total_usd"]
groupes_financement = pd.qcut(
    financement_test.rank(method="first"), q=3,
    labels=["Financement faible", "Financement moyen", "Financement élevé"]
)
fig, ax = plt.subplots(figsize=(10, 5.8))
couleurs_financement = ["#e07a2d", "#2563eb", "#2e8b57"]
for groupe, couleur in zip(groupes_financement.cat.categories, couleurs_financement):
    indices = groupes_financement[groupes_financement == groupe].index
    profils = X_test_scaled.loc[indices]
    probabilites = [
        probabilite_moyenne("relationships", valeur, profils)
        for valeur in grille_relationships
    ]
    ax.plot(grille_relationships, probabilites, color=couleur, linewidth=2.5, label=groupe)
ax.set_title("Probabilité prédite selon relationships et le financement")
ax.set_xlabel("Nombre de relations (relationships)")
ax.set_ylabel("Probabilité moyenne prédite de rachat")
ax.set_ylim(0, 1)
ax.set_xticks(range(0, int(grille_relationships.max()) + 1, 5))
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda valeur, _: f"{valeur:.0%}"))
ax.grid(axis="y", color="#d0d5dd", linewidth=0.7)
ax.set_axisbelow(True)
ax.legend(frameon=False, loc="lower right")
fig.subplots_adjust(left=0.11, right=0.98, top=0.9, bottom=0.17)

fig.savefig(dossier_figures / "regression_relationships_par_financement.png", dpi=180)
plt.close(fig)

# 12.5 Matrice de confusion en carte de chaleur (question 2)
fig, ax = plt.subplots(figsize=(6.5, 5.2))
image = ax.imshow(matrice, cmap="Blues")
ax.set_title("Matrice de confusion")
ax.set_xlabel("Classe prédite")
ax.set_ylabel("Classe réelle")
ax.set_xticks([0, 1], labels=["Fermée", "Rachetée"])
ax.set_yticks([0, 1], labels=["Fermée", "Rachetée"])
for ligne in range(matrice.shape[0]):
    for colonne in range(matrice.shape[1]):
        ax.text(colonne, ligne, str(matrice[ligne, colonne]), ha="center", va="center",
                color="white" if matrice[ligne, colonne] > matrice.max() / 2 else "#202938",
                fontsize=14, fontweight="bold")
fig.colorbar(image, ax=ax, label="Nombre de startups")
fig.tight_layout()

fig.savefig(dossier_figures / "regression_matrice_confusion.png", dpi=180, bbox_inches="tight")
plt.close(fig)

# 12.6 Probabilité de rachat selon le financement (question 3)
grille_financement = np.geomspace(
    df["funding_total_usd"].min(), df["funding_total_usd"].max(), 100
)
probabilites_financement = [
    probabilite_moyenne("log_funding", np.log(montant))
    for montant in grille_financement
]
fig, ax = plt.subplots(figsize=(10, 5.8))
ax.plot(grille_financement / 1_000_000, probabilites_financement,
        color="#2563eb", linewidth=2.6)
ax.set_xscale("log")
ax.set_title("Probabilité prédite de rachat selon le financement")
ax.set_xlabel("Financement total (millions de dollars, échelle logarithmique)")
ax.set_ylabel("Probabilité moyenne prédite de rachat")
ax.set_ylim(0, 1)
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda valeur, _: f"{valeur:.0%}"))
ax.grid(axis="both", color="#d0d5dd", linewidth=0.7)
ax.set_axisbelow(True)
fig.subplots_adjust(left=0.11, right=0.98, top=0.9, bottom=0.17)

fig.savefig(dossier_figures / "regression_probabilite_financement.png", dpi=180)
plt.close(fig)

print("\nGraphiques enregistrés dans :", dossier_figures)


