Conclusion et réflexion stratégique
1. Quels sont les trois facteurs les plus déterminants de la réussite selon votre étude ?
2. Quelles politiques d’investissement recommanderiez-vous à l’incubateur ?
3. Quels graphiques ou indicateurs présenterez-vous pour convaincre des investisseurs ?
4. Quelles limites votre modèle présente-t-il ?

-----
1. Quels sont les trois facteurs les plus déterminants de la réussite selon votre étude ?

1) Le réseau (relationships)

* Il a la plus forte corrélation avec le succès (0,35). texte/texte_correlation.md
* À financement égal, une grande équipe réussit beaucoup plus. Une startup peu financée mais bien entourée réussit à 74 %, contre 58 % pour une startup très financée avec un petit réseau. texte/texte_correlation.md
  
2) Le financement (en logarithme). Il compte, mais avec des rendements décroissants.
* Le taux de succès passe de 44 % à 66 %, 74 %, puis 76 % selon le quartile de financement. texte/texte_correlation.md
* Même dans le quartile le plus financé, environ 1 startup sur 4 a fermé.  texte/texte_correlation.md
* Sans le logarithme, la corrélation tombe à 0,04, car quelques startups à plusieurs milliards faussent tout. texte/texte_correlation.md
  
3) L'avancement concret (étapes franchies / milestones).
* Sa corrélation avec le succès est de 0,32. texte/texte_correlation.md
* Dans l'ACP, les startups bien financées avec beaucoup d'étapes sont rachetées à 87 %, contre 46 % pour les peu financées qui avancent peu. texte/texte_acp.md


2. Quelles politiques d’investissement recommanderiez-vous à l’incubateur ?

* Sélectionner sur le réseau et l'avancement, pas seulement sur l'argent levé. L'argent seul est un mauvais critère : au-delà de 10 M$, le gain devient faible texte/texte_correlation.md

* Privilégier la diversification. Le capital est très concentré (moyenne 25 M$, médiane 10 M$). Mieux vaut soutenir beaucoup de startups « normales » (autour de 10 M$) avec un accompagnement réseau que quelques géantes. texte/analyse_descriptive.md

* Faire du réseau un service de l'incubateur : mise en relation avec des investisseurs, des partenaires et des acheteurs potentiels, surtout pour les startups peu financées. texte/texte_correlation.md

* Accompagnement selon le profil ACP :
    * peu financées et peu avancées : objectifs concrets (produit, premiers clients) ;
    * bien financées et avancées : préparer le rachat ;
    * bien financées mais avançant peu : revoir la stratégie. texte/texte_acp.md

* Se rapprocher du Massachusetts et de New York, en plus de la Californie. La Californie offre le plus de choix et d'acheteurs, les deux autres un meilleur taux de réussite. texte/analyse_descriptive.md

* Critères différents selon le secteur. Hardware, cleantech (41 % de succès) et biotech lèvent beaucoup mais réussissent peu ou ont peu d'étapes. On ne leur demande donc pas les mêmes indicateurs qu'à un logiciel. texte/texte_correlation.md


3. Quels graphiques ou indicateurs présenterez-vous pour convaincre des investisseurs ?

- regression_coefficients.png (odds ratios) : le réseau pèse plus que l'argent.

- correlation_succes_financement.png : succès par quartile de financement, avec les rendements décroissants.

- acp_plan.png : les profils de startups et leurs taux de rachat (87 %, 72 %, 46 %).

- barres_taux_etats.png : où les startups réussissent le plus.

- regression_matrice_confusion.png : pour montrer la fiabilité du modèle, honnêtement.

Indicateurs clés :
* taux de succès de base : 65 % ; texte/analyse_descriptive.md
* précision du modèle : 74,6 % contre 64,9 % pour la simple classe majoritaire ; regression.py
* 87 % de rachat pour le profil « bien financé + beaucoup d'étapes », contre 46 %  pour le profil « en déclin ». texte/texte_acp.md


4. Quelles limites votre modèle présente-t-il ?

Données
* Succès = « rachetée », pas rentabilité ni croissance. Toutes les startups sont soit rachetées, soit fermées, aucune n'est encore active. Le taux de 65 % ne représente donc pas les startups en général : c'est un biais de survie.
texte/notes_donnees.md.  texte/analyse_descriptive.md

* Pas de valorisation ni d'effectif. Vous avez utilisé des substituts imparfaits : relationships pour l'équipe et milestones pour la valorisation.
texte/notes_donnees.md.  texte/texte_acp.md


* Échantillon dominé par la Californie (53 %). Les petits États sont regroupés dans « Autres » (seuil de 15, arbitraire) et les chiffres du Colorado ou de l'Illinois sont peu fiables.
texte/notes_donnees.md

* 83 startups à dates incohérentes (âges négatifs). Elles sont retirées de l'ACP et de la corrélation (13 startups sur les variables concernées), mais conservées dans la régression.
texte/notes_donnees.md   texte/texte_acp.md.  regression.py.  texte/texte_correlation.md


Modèle
* Variables limitées. La régression n'utilise que log_funding, relationships et l'État. Elle ne contient ni secteur, ni milestones, ni VC/business angels, ni tours de financement, alors que la corrélation montre que certaines de ces variables comptent.
regression.py, bloc « Préparation des variables explicatives ».

* Précision modeste : 74,6 % contre 64,9 % de référence, soit environ +10 points. Pour les startups fermées, précision et rappel sont d'environ 0,6 (26 faux positifs et 21 faux négatifs sur 185). regression.py

* Petit jeu de test (185 startups, un seul découpage 80/20) : la précision peut varier selon le découpage. Une validation croisée serait plus solide.
regression.py

* Pas de test de significativité (p-values, intervalles de confiance) sur les odds ratios.

* Hypothèse de linéarité de la régression logistique, sans interactions. Pourtant, vos propres résultats montrent un effet croisé entre financement et réseau.


Interprétation
* Corrélation ≠ causalité. Une startup rachetée a peut-être plus de relations parce que des acheteurs l'ont contactée, et pas l'inverse. Le financement est aussi cumulé jusqu'à la date de collecte, donc les startups anciennes sont avantagées. texte_correlation.md texte/analyse_descriptive.md

* ACP : les deux axes ne résument que 78 % de l'information, et les groupes se chevauchent au centre du plan. texte/texte_acp.md.
* Données anciennes : elles ne reflètent pas forcément le marché actuel.





