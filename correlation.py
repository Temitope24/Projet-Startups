import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from outils import charger_donnees

df = charger_donnees()
print(df.shape)  # (922, 27)

# on enlève les startups où age_last_funding_year est négatif (comme dans acp.py), 13 lignes, il en reste 909
# on fait ça que pour la matrice de corrélation parce que l'âge est dedans
# pour le reste (tranches de financement, secteurs) on garde les 922
df_age = df[df["age_last_funding_year"] >= 0]
print(df_age.shape)  # (909, 27)


# 1. matrice de corrélation

# variables :
# log_funding = financement (en log comme dit dans le README, sinon les startups à plusieurs milliards écrasent tout)
# relationships = taille de l'équipe (pas d'effectif dans le dataset)
# funding_rounds = nombre de tours de financement
# milestones = étapes franchies
# age_last_funding_year = âge
# labels = succès (0 ou 1)
# la valorisation existe pas dans le dataset donc on peut pas la calculer
# on la remplace pas par le financement sinon on compare le financement avec lui même
colonnes = ["log_funding", "relationships", "funding_rounds", "milestones", "age_last_funding_year", "labels"]

R = df_age[colonnes].corr()  # corrélation de pearson
print(np.round(R, 2))

# vérif avec la formule du cours r = cov(x,y) / (sx * sy) pour financement / relations
x = df_age["log_funding"]
y = df_age["relationships"]
cov = ((x - x.mean()) * (y - y.mean())).mean()
r = cov / (x.std(ddof=0) * y.std(ddof=0))  # ddof=0 pour diviser par n comme dans le cours
print(r)  # 0.317, pareil que pandas

# pourquoi le log : avec le montant normal la corrélation avec le succès est presque 0
print(df_age["funding_total_usd"].corr(df_age["labels"]))  # 0.04
print(df_age["log_funding"].corr(df_age["labels"]))  # 0.29

# résultats (arrondis) :
# financement / relations = 0.32
# les plus forts : âge / financement = 0.52, relations / étapes = 0.51, financement / tours = 0.47
# avec le succès : relations 0.35, étapes 0.32, financement 0.29, tours 0.20, âge 0.06
# donc le succès est un peu plus lié aux relations et aux étapes qu'à l'argent
# attention labels c'est que des 0 et des 1, ça dit juste si les rachetées ont en moyenne des valeurs plus hautes

noms = ["financement", "relations", "tours", "étapes", "âge", "succès"]
plt.figure(figsize=(7, 6))
sns.heatmap(R, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1, xticklabels=noms, yticklabels=noms)
plt.xticks(rotation=45)
plt.title("matrice de corrélation (909 startups)")
plt.savefig("figures/correlation_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()


# 2. nuages de points

# financement / relations, couleur = rachetée ou fermée
# pour lire le log : 14 = environ 1 M$, 16 = environ 9 M$, 18 = environ 65 M$
fermees = df[df["labels"] == 0]
rachetees = df[df["labels"] == 1]

plt.scatter(fermees["log_funding"], fermees["relationships"], s=10, alpha=0.5, color="tab:orange", label="fermée")
plt.scatter(rachetees["log_funding"], rachetees["relationships"], s=10, alpha=0.5, color="tab:blue", label="rachetée")
plt.xlabel("logarithme du financement")
plt.ylabel("relations (taille de l'équipe)")
plt.title("financement et taille de l'équipe")
plt.legend()
plt.savefig("figures/correlation_nuage_financement_relations.png", dpi=150, bbox_inches="tight")
plt.close()
# les points montent un peu mais c'est très étalé (r = 0.32)
# les bleues (rachetées) sont plutôt en haut et les orange (fermées) en bas, à tous les niveaux de financement

# âge / financement (sans les âges négatifs)
fermees = df_age[df_age["labels"] == 0]
rachetees = df_age[df_age["labels"] == 1]

plt.scatter(fermees["age_last_funding_year"], fermees["log_funding"], s=10, alpha=0.5, color="tab:orange", label="fermée")
plt.scatter(rachetees["age_last_funding_year"], rachetees["log_funding"], s=10, alpha=0.5, color="tab:blue", label="rachetée")
plt.xlabel("âge au dernier financement (années)")
plt.ylabel("logarithme du financement")
plt.title("âge et financement")
plt.legend()
plt.savefig("figures/correlation_nuage_age_financement.png", dpi=150, bbox_inches="tight")
plt.close()
# r = 0.52 : les startups plus vieilles ont levé plus d'argent, normal elles ont eu plus de temps
# en bas à gauche les toutes jeunes startups avec presque pas d'argent sont presque toutes orange

tres_petites = df[df["funding_total_usd"] < 100000]
print(len(tres_petites), tres_petites["labels"].sum())  # 26 startups à moins de 100 000 $, que 2 rachetées


# 3. est ce que les plus financées réussissent toujours ?

# la corrélation suffit pas, on coupe le financement en 4 groupes de même taille (les quartiles)
# et on regarde le taux de succès dans chaque groupe
# pandas calcule les quartiles avec la formule du cours : position = 1 + p(n - 1)
print(df["funding_total_usd"].quantile([0.25, 0.5, 0.75]))  # 2.7 M$, 10 M$, 24.7 M$

tranches = ["moins de 2,7 M$", "2,7 à 10 M$", "10 à 24,7 M$", "plus de 24,7 M$"]
df["tranche"] = pd.qcut(df["funding_total_usd"], 4, labels=tranches)
taux_tranche = df.groupby("tranche", observed=True)["labels"].mean()
print(taux_tranche)  # 44 %, 66 %, 74 %, 76 %
print(df["tranche"].value_counts())  # pas pile 230 partout car beaucoup de startups ont levé pile 10 M$

plus_financees = df[df["tranche"] == "plus de 24,7 M$"]
print((plus_financees["labels"] == 0).sum(), len(plus_financees))  # 56 fermées sur 231, donc 1 sur 4

plt.figure(figsize=(8, 5))
plt.bar(tranches, taux_tranche.values * 100)
plt.axhline(df["labels"].mean() * 100, color="grey", linestyle="--", label="moyenne (65 %)")
plt.title("taux de succès selon le financement")
plt.xlabel("financement total")
plt.ylabel("startups rachetées (%)")
plt.legend()
plt.savefig("figures/correlation_succes_financement.png", dpi=150, bbox_inches="tight")
plt.close()

# à argent égal, est ce que la taille de l'équipe change quelque chose ?
# petite équipe = 5 relations ou moins (5 c'est la médiane), grande équipe = plus de 5
df["grande_equipe"] = df["relationships"] > 5
print(pd.crosstab(df["tranche"], df["grande_equipe"], values=df["labels"], aggfunc="mean").round(2))
# petite équipe : 32 %, 50 %, 61 %, 58 %
# grande équipe : 74 %, 80 %, 85 %, 86 %
# une startup avec peu d'argent mais une grande équipe (74 %) réussit plus qu'une très financée avec une petite équipe (58 %)
# mais attention une startup rachetée a peut être plus de relations parce qu'elle a réussi, pas l'inverse


# 4. secteur et succès

# le secteur c'est du texte, pas un nombre, donc on peut pas faire de corrélation
# on calcule le taux de succès par secteur (comme dans descriptive.py) et le nombre de startups
secteurs = df.groupby("category_group")["labels"].agg(["count", "mean"])
moyenne = df["labels"].mean()  # 0.65

# est ce qu'un écart est fiable ou juste du hasard ?
# écart en nombre de startups = (taux du secteur - moyenne) * nombre de startups
# le hasard fait varier ce nombre d'environ racine(n * 0.65 * 0.35) startups (c'est l'écart-type)
# si l'écart est plus grand que 2 fois ça, c'est sûrement pas le hasard
secteurs["ecart"] = (secteurs["mean"] - moyenne) * secteurs["count"]
secteurs["hasard"] = np.sqrt(secteurs["count"] * moyenne * (1 - moyenne))
secteurs["fiable"] = abs(secteurs["ecart"]) > 2 * secteurs["hasard"]
secteurs = secteurs.sort_values("mean")
print(secteurs.round(2))
# fiables en dessous : public_relations 40 %, hardware 41 %, cleantech 41 %, ecommerce 44 %
# fiable au dessus : enterprise 77 % (73 startups)
# analytics 84 % et security 79 % ont l'air très bien mais que 19 startups chacun, ça peut être le hasard

etiquettes = []
for s in secteurs.index:
    etiquettes.append(s + " (" + str(secteurs.loc[s, "count"]) + ")")

plt.figure(figsize=(8, 7))
plt.barh(etiquettes, secteurs["mean"] * 100)
plt.axvline(moyenne * 100, color="grey", linestyle="--", label="moyenne (65 %)")
plt.title("taux de succès par secteur (nombre de startups entre parenthèses)")
plt.xlabel("startups rachetées (%)")
plt.legend()
plt.savefig("figures/correlation_succes_secteurs.png", dpi=150, bbox_inches="tight")
plt.close()


# 5. secteurs atypiques : on regarde aussi l'argent, les relations et les étapes de chaque secteur
# médiane pour le financement car quelques montants énormes faussent la moyenne
profils = df.groupby("category_group").agg(
    succes=("labels", "mean"),
    financement_median=("funding_total_usd", "median"),
    relations=("relationships", "mean"),
    etapes=("milestones", "mean"),
)
print(profils.sort_values("financement_median", ascending=False).round(2))
# cleantech et hardware : médiane 23.5 M$ et 20 M$ (le double de la médiane générale 10 M$) mais que 41 % de succès
# biotech et semiconductor : les plus financés (43.4 M$ et 26 M$), peu de relations, presque pas d'étapes (0.6)
#   mais succès dans la moyenne (65 % et 69 %) -> secteurs de recherche, longs et chers
# ecommerce : peu d'argent (2.6 M$) et peu de succès (44 %)
