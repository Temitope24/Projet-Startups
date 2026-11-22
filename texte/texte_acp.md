## Partie 4 : Analyse en composantes principales (ACP)

### 1. Ce que nous avons mis dans l'ACP

Nous avons gardé 4 variables disponibles :
- **le financement**, exprimé en logarithme ;
- **le nombre de relations** ;
- **l'âge au dernier financement** ;
- **le nombre d'étapes clés** (milestones).

Le dataset ne contient ni l'effectif ni la valorisation. Les quatre variables disponibles ci-dessus ne remplacent pas directement ces deux mesures : elles décrivent le financement, le réseau, l'ancienneté au dernier financement et les étapes clés observées.

Le statut rachetée/fermée est une variable illustrative : il n'est pas intégré au calcul de l'ACP. Il sert à comparer les positions des groupes sur le plan factoriel, avec vert pour rachetée et rouge pour fermée.

Nous avons retiré 13 startups : leur dernier financement était daté **avant** leur création, ce qui est impossible. Il reste 909 startups.

### 2. Combien d'axes garder ? (éboulis)

L'ACP résume nos 4 variables standardisées en quelques axes. Les deux premiers ont une valeur propre supérieure à 1 (1,72 et 1,41), et nous les retenons avec le critère de Kaiser. Cette retenue est confortée par la chute des valeurs propres après le deuxième axe : elles passent de 1,41 à 0,46.

À eux deux, les axes résument **78,2 % de la variance totale** des quatre variables standardisées. Ce pourcentage décrit la synthèse de l'ACP ; il ne mesure pas la capacité à prédire le rachat.

*Question de réflexion : comment interpréter cette synthèse sans la confondre avec une prédiction du statut ?*

### 3. Que veulent dire les axes ? (cercle des corrélations)

Chaque flèche représente une variable. Sa position horizontale indique sa corrélation avec l’axe 1 et sa position verticale, sa corrélation avec l’axe 2. Par exemple, le financement est positivement associé aux deux axes : sa flèche pointe donc vers le haut à droite. Les quatre flèches pointent vers la droite parce que leurs corrélations avec l’axe 1 sont toutes positives.

| Variable | Corrélation avec l'axe 1 | Corrélation avec l'axe 2 |
|---|---:|---:|
| Financement | +0,77 | +0,43 |
| Nombre de relations | +0,76 | −0,44 |
| Âge au dernier financement | +0,52 | +0,72 |
| Nombre d'étapes clés | +0,53 | −0,71 |

Toutes les flèches vont vers la droite parce que les quatre variables sont positivement corrélées à l'axe 1. L'axe 1 traduit donc une tendance commune aux quatre variables, surtout au financement et au nombre de relations : les profils davantage financés et connectés se situent plutôt à droite, les autres plutôt à gauche. Cela ne signifie pas que chaque startup possède des valeurs élevées pour les quatre variables.

La direction verticale vient de la corrélation avec l'axe 2. L'âge au dernier financement monte fortement vers le haut, tandis que le nombre d'étapes clés descend nettement vers le bas ; le financement monte aussi légèrement et le nombre de relations descend légèrement. Ici, **« ancienneté » désigne l'âge de la startup au dernier financement, pas son âge actuel**. L'axe 2 oppose donc principalement l'âge au dernier financement au nombre d'étapes clés. Il ne mesure ni une vitesse de progression ni un ratio entre étapes clés et âge.

Par exemple, le financement a pour coordonnées (+0,77 ; +0,43) : sa flèche va vers le haut à droite. Le nombre d'étapes clés a pour coordonnées (+0,53 ; −0,71) : sa flèche va vers le bas à droite.

Ces nombres sont des corrélations, comprises entre −1 et +1 : ils ne représentent ni des années, ni des euros, ni des nombres d'étapes. Ils ne doivent pas être confondus avec les coordonnées des startups sur le plan factoriel.

Plus l'extrémité d'une flèche est proche du cercle, mieux la variable est représentée par les deux premiers axes. Le cercle sert donc à interpréter les directions du plan factoriel : la direction des variables y est lisible dans le cercle, tandis que le plan factoriel montre où se placent les startups.

### 4. Quels groupes de startups ? (plan factoriel)

Chaque point est une startup. Les rachetées (vert) sont surtout à droite du plan, les fermées (rouge) surtout à gauche :

L’axe horizontal distingue principalement les startups selon leur financement et leur nombre de relations : les profils davantage financés et connectés se situent plutôt à droite, les autres plutôt à gauche. L’axe vertical oppose principalement l’âge au dernier financement, vers le haut, au nombre d’étapes clés, vers le bas. Une entreprise peut toutefois cumuler une ancienneté élevée et de nombreuses étapes clés : ces deux effets peuvent alors se compenser sur l’axe vertical. Les graduations sont des coordonnées d’ACP, pas des années, des montants ou des nombres d’étapes.

- parmi les startups situées à gauche du plan, 52,2 % ont été rachetées ;
- parmi les startups situées à droite du plan, 79,5 % ont été rachetées.

Les découpages du plan ci-dessous sont purement descriptifs, pas des groupes issus d'un clustering :
- dans la zone supérieure gauche, 46,2 % des startups ont été rachetées ;
- dans la zone inférieure droite, 86,6 % des startups ont été rachetées.

Dans cet échantillon, la proportion de startups rachetées est donc plus élevée dans certaines zones du plan. Cependant, les deux statuts se chevauchent fortement : au milieu du graphique, rachetées et fermées se mélangent. Il ne faut pas en déduire qu'une position du plan cause un rachat, ni assimiler automatiquement rachat à réussite générale ou fermeture à toute forme d'échec.

*Question de réflexion : comment décrire les différences entre zones sans les présenter comme des catégories mesurées ou des prédictions ?*

### 5. Comment adapter l'accompagnement ?

Les pistes suivantes restent des hypothèses à approfondir, pas des décisions démontrées par l'ACP :
- pour les startups situées à gauche du plan, examiner si un accompagnement sur le financement, le réseau ou les étapes clés est pertinent ;
- pour les startups situées dans la zone inférieure droite du plan, explorer les caractéristiques associées à une proportion plus élevée de rachats dans cet échantillon ;
- vérifier ces pistes avec d'autres données, notamment l'effectif et la valorisation, qui ne sont pas disponibles ici.