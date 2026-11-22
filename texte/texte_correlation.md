## Partie 2 : Corrélation et dépendance

### Ce qu'on a fait

On a calculé la corrélation (celle du cours) entre 6 variables : le financement, les relations (à la place de la taille de l'équipe, qui n'est pas dans le dataset), le nombre de tours de financement, les étapes franchies (milestones), l'âge et le succès.

La valorisation n'est pas dans le dataset, donc on ne peut pas la calculer. On ne l'a pas remplacée par le financement, sinon on comparerait le financement avec lui-même.

Pour le financement on a pris le logarithme. Avec les montants normaux, la corrélation avec le succès est presque nulle (0,04) parce que quelques startups à plusieurs milliards faussent tout. Avec le log on trouve 0,29.

Pour la matrice, on a enlevé les 13 startups qui ont un âge négatif, comme dans l'ACP (il en reste 909). Pour le reste on a gardé les 922 startups.

### 2.1 Corrélation entre le financement, le nombre d'employés et la valorisation

Financement et relations : 0,32. C'est un lien moyen : en général les startups qui lèvent plus d'argent ont plus de relations, mais il y a beaucoup d'exceptions.

Les liens les plus forts de la matrice (heatmap) sont entre l'âge et le financement (0,52), les relations et les étapes (0,51), et le financement et le nombre de tours (0,47).

Avec le succès, toutes les corrélations sont positives mais assez faibles : relations 0,35, étapes 0,32, financement 0,29, tours 0,20 et âge 0,06. Le succès est donc un peu plus lié aux relations et aux étapes qu'à l'argent. Comme le succès vaut seulement 0 ou 1, il faut lire ces chiffres avec prudence.

*Question de réflexion : pour choisir une startup, faut-il regarder l'argent qu'elle a levé ou plutôt son réseau ?*

**Les startups les mieux financées réussissent-elles systématiquement ?**

Non. On a coupé les startups en 4 groupes de même taille selon le financement (les quartiles) et calculé le taux de succès de chaque groupe :

| Financement | moins de 2,7 M$ | 2,7 à 10 M$ | 10 à 24,7 M$ | plus de 24,7 M$ |
|---|---|---|---|---|
| Toutes les startups | 44 % | 66 % | 74 % | 76 % |
| Petite équipe (5 relations ou moins) | 32 % | 50 % | 61 % | 58 % |
| Grande équipe | 74 % | 80 % | 85 % | 86 % |

Plus une startup est financée, plus elle a de chances d'être rachetée, mais ça augmente de moins en moins (seulement 2 points entre les deux derniers groupes). Et même dans le groupe le plus financé, 56 startups sur 231 ont fermé, donc environ 1 sur 4.

À financement égal, les startups avec une grande équipe réussissent beaucoup plus. Une startup peu financée avec une grande équipe (74 %) réussit plus souvent qu'une startup très financée avec une petite équipe (58 %).

*Question de réflexion : l'incubateur doit-il donner plus d'argent aux startups, ou les aider à se faire un réseau ?*

**Que cela suggère-t-il sur la qualité du management ?**

On n'a aucune donnée sur le management, donc on ne peut pas conclure directement. Ce qu'on peut dire, c'est que l'argent ne suffit pas : à financement égal, d'autres choses font la différence (le réseau, les étapes franchies, et peut-être la façon dont la startup est dirigée).

Attention aussi : une startup rachetée a peut-être plus de relations parce qu'elle a réussi (des acheteurs l'ont contactée), et pas l'inverse. Une corrélation ne prouve pas une cause.

### 2.2 Nuages de points et heatmap

Financement et relations : les points montent un peu mais ils sont très étalés. À tous les niveaux de financement, les startups rachetées (en bleu) sont plutôt en haut et les fermées (en orange) plutôt en bas.

Âge et financement : les startups plus vieilles ont levé plus d'argent (0,52), c'est normal, elles ont eu plus de temps. Les très jeunes startups qui n'ont presque pas d'argent ont presque toutes fermé : sur les 26 qui ont levé moins de 100 000 $, seulement 2 ont été rachetées.

*Question de réflexion : faut-il juger une jeune startup sur l'argent qu'elle a déjà levé, alors qu'elle a eu moins de temps que les autres ?*

**Quelles tendances entre secteur et succès ?**

Le secteur n'est pas un nombre, donc on a calculé le taux de succès de chaque secteur. Pour savoir si un écart avec la moyenne (65 %) est fiable, on l'a comparé à l'écart qu'on peut avoir juste par hasard (avec l'écart-type) :
- en dessous de la moyenne : public_relations (40 %), hardware (41 %), cleantech (41 %) et ecommerce (44 %) ;
- au-dessus : enterprise (77 %, sur 73 startups) ;
- analytics (84 %) et security (79 %) ont l'air très bons, mais ils n'ont que 19 startups chacun, donc l'écart peut venir du hasard ;
- les gros secteurs (software, web, mobile) sont dans la moyenne.

*Question de réflexion : l'incubateur doit-il éviter certains secteurs, ou accompagner autrement les startups de hardware et de cleantech ?*

**Certaines industries présentent-elles des profils atypiques ?**

Oui :
- cleantech et hardware lèvent beaucoup d'argent (médiane de 23,5 M$ et 20 M$, le double de la médiane générale de 10 M$) mais seulement 41 % sont rachetées ;
- biotech et semiconductor sont les plus financés (médiane de 43,4 M$ et 26 M$) mais ont peu de relations et presque pas d'étapes franchies. Ce sont des secteurs de recherche, longs et chers, et pourtant leur taux de succès est dans la moyenne (65 % et 69 %) ;
- ecommerce lève peu (2,6 M$) et réussit peu (44 %).

*Question de réflexion : faut-il des critères différents selon le secteur, par exemple ne pas demander beaucoup d'étapes franchies à une biotech ?*
