## Partie 4 : Analyse en composantes principales (ACP)

### 1. Ce que nous avons mis dans l'ACP

Nous avons gardé 4 variables :
- **l'argent levé** par la startup (en logarithme, car les montants sont très étalés) ;
- **le nombre de relations** (contacts, partenaires) ;
- **l'âge** de la startup à son dernier financement ;
- **le nombre d'étapes franchies** (milestones).

Le dataset ne contient ni la valorisation ni le nombre d'employés. Nous avons donc utilisé les étapes franchies à la place de la valorisation, et le nombre de relations à la place de la taille de l'équipe. Ce sont des remplaçants imparfaits, pas les vraies mesures.

Le succès (rachetée ou fermée) n'est pas dans le calcul, car c'est une simple réponse oui/non. Il sert seulement à colorier les startups sur le graphique : vert = rachetée, rouge = fermée.

Nous avons retiré 13 startups : leur dernier financement était daté **avant** leur création, ce qui est impossible. Il reste 909 startups.

### 2. Combien d'axes garder ? (éboulis)

L'ACP résume nos 4 variables en quelques axes. Seuls les deux premiers axes ont une valeur propre supérieure à 1 (1,72 et 1,41) : d'après le critère de Kaiser, nous gardons ces deux axes. Après le deuxième axe, les valeurs chutent fortement (0,46 puis 0,41).

À eux deux, ils résument **78 % de l'information** des 4 variables. Les deux autres axes apportent peu.

*Question de réflexion : un résumé qui garde 78 % de l'information suffit-il pour orienter les choix d'investissement de l'incubateur ?*

### 3. Que veulent dire les axes ? (cercle des corrélations)

Chaque flèche est une variable. Plus la flèche va vers la droite, plus la variable est liée à l'axe 1 ; plus elle va vers le haut ou le bas, plus elle est liée à l'axe 2.

| Variable | Axe 1 | Axe 2 |
|---|---:|---:|
| Argent levé | 0,77 | 0,43 |
| Nombre de relations | 0,76 | −0,44 |
| Âge au dernier financement | 0,52 | 0,72 |
| Étapes franchies | 0,53 | −0,71 |

**Axe 1 (horizontal) : la taille de la startup.**
Toutes les flèches vont vers la droite, surtout l'argent et les relations. Plus une startup est à droite, plus elle a en général d'argent, de relations et d'étapes franchies. Cet axe représente surtout la **capacité financière**.

**Axe 2 (vertical) : l'âge face aux étapes franchies.**
- En haut : les startups plus âgées à leur dernier financement, avec peu d'étapes franchies.
- En bas : les startups qui ont franchi beaucoup d'étapes.

On peut le lire comme une opposition entre **maturité** (en haut) et **dynamisme** (en bas).

Toutes les flèches arrivent presque jusqu'au cercle : les 4 variables sont bien résumées par ces deux axes.

*Question de réflexion : pour choisir une startup, l'incubateur doit-il regarder seulement l'argent qu'elle a levé, ou aussi son réseau et les étapes qu'elle a franchies ?*

### 4. Quels groupes de startups ? (plan factoriel)

Chaque point est une startup. Les rachetées (vert) sont surtout à droite, les fermées (rouge) surtout à gauche :
- parmi les startups **à gauche** (moins financées, moins de relations), **52 %** ont été rachetées ;
- parmi les startups **à droite** (plus financées, plus de relations), **80 %** ont été rachetées.

Pour comparer, la moyenne de l'échantillon est d'environ 65 %.

On voit trois profils :
- **bien financées, avec beaucoup d'étapes franchies** (en bas à droite) : ce sont celles qui réussissent le plus, **87 %** rachetées ;
- **bien financées mais plus âgées, avec moins d'étapes** (en haut à droite) : elles réussissent bien, mais un peu moins, **72 %** rachetées ;
- **peu financées et plus âgées, avec peu d'étapes** (en haut à gauche) : ce sont celles qui échouent le plus, **46 %** seulement rachetées. C'est le groupe « en déclin ».

Attention : ces groupes ne sont pas totalement séparés. Au milieu du graphique, rachetées et fermées se mélangent. Être bien financée et avancer augmente les chances de rachat, mais ne les garantit pas. Et l'ACP montre des liens, pas des causes.

*Question de réflexion : l'incubateur doit-il aider en priorité les petites startups à grandir, ou miser sur celles qui sont déjà bien placées ?*

### 5. Comment adapter l'accompagnement ?

- **Startups peu financées qui avancent peu** : les aider à franchir des étapes concrètes (sortir un produit, trouver des premiers clients) et à développer leur réseau.
- **Startups bien financées avec beaucoup d'étapes** : les aider à lever plus d'argent et à préparer un rachat.
- **Startups bien financées mais qui avancent moins** : refaire le point sur leur stratégie pour qu'elles franchissent de nouvelles étapes.
