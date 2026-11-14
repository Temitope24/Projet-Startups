## Partie 4 : Analyse en composantes principales (ACP)

### 1. Ce que nous avons mis dans l'ACP

Nous avons gardé 4 variables :
- **l'argent levé** par la startup ;
- **le nombre de relations** (contacts, partenaires) ;
- **l'âge** de la startup à son dernier financement ;
- **le nombre d'étapes franchies** (milestones).

Le dataset ne contient ni la valorisation ni le nombre d'employés. Nous avons donc remplacé la valorisation par les étapes franchies, et la taille de l'équipe par le nombre de relations.

Le succès (rachetée ou fermée) n'est pas dans le calcul, car c'est une simple réponse oui/non. Il sert seulement à colorier les startups sur le graphique : vert = rachetée, rouge = fermée.

Nous avons retiré 13 startups : leur dernier financement était daté **avant** leur création, ce qui est impossible. Il reste 909 startups.

### 2. Combien d'axes garder ? (éboulis)

L'ACP résume nos 4 variables en quelques axes. Seuls les deux premiers axes ont une valeur supérieure à 1 (1,72 et 1,41). Nous gardons donc ces deux axes.

À eux deux, ils résument **78 % de l'information**. Les deux autres axes apportent très peu.

*Question de réflexion : garder 78 % de l'information suffit-il pour prendre des décisions d'investissement ?*

### 3. Que veulent dire les axes ? (cercle des corrélations)

**Axe 1 (horizontal) : la taille de la startup.**
Toutes les variables vont vers la droite, surtout l'argent et les relations. Plus une startup est à droite, plus elle a d'argent, de relations et d'étapes franchies. Cet axe représente la **capacité financière**.

**Axe 2 (vertical) : l'âge face aux étapes franchies.**
- En haut : les startups plus âgées qui ont franchi peu d'étapes. Elles avancent **lentement**.
- En bas : les startups qui ont franchi beaucoup d'étapes pour leur âge. Elles avancent **vite**.

Toutes les flèches touchent presque le cercle : les 4 variables sont bien résumées par ces deux axes.

*Question de réflexion : pour choisir une startup, faut-il regarder seulement l'argent qu'elle a levé, ou aussi son réseau et les étapes qu'elle a franchies ?*

### 4. Quels groupes de startups ? (plan factoriel)

Chaque point est une startup. Les rachetées (vert) sont surtout à droite, les fermées (rouge) surtout à gauche :
- parmi les **petites startups**, 52 % ont été rachetées ;
- parmi les **grosses startups**, 80 % ont été rachetées.

On voit trois profils :
- **grosses startups qui avancent vite** : ce sont celles qui réussissent le plus (87 % rachetées) ;
- **grosses startups qui avancent lentement** : elles réussissent bien, mais un peu moins ;
- **petites startups qui avancent lentement** : ce sont celles qui échouent le plus (46 % rachetées).

Attention : ces groupes ne sont pas totalement séparés. Au milieu du graphique, rachetées et fermées se mélangent. Être grande et rapide augmente les chances de réussite, mais ne les garantit pas.

*Question de réflexion : l'incubateur doit-il aider en priorité les petites startups à grandir, ou miser sur celles qui sont déjà grosses ?*

### 5. Comment adapter l'accompagnement ?

- **Petites startups lentes** : les aider à franchir des étapes concrètes (sortir un produit, trouver des premiers clients) et à se faire des contacts.
- **Grosses startups rapides** : les aider à lever plus d'argent et à préparer un rachat.
- **Grosses startups lentes** : refaire le point sur leur stratégie pour qu'elles avancent de nouveau.