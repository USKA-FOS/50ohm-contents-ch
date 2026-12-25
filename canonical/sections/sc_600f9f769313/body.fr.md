Dans les sections [sec:strommessung], [sec:spannungsmessung] et [sec:strom_spannung_messung_2], il est expliqué comment mesurer correctement le courant et la tension et quelles sont les propriétés des résistances internes des appareils de mesure. Si les appareils de mesure ne sont pas correctement intégrés dans le circuit, on obtient des affichages erronés ou absurdes ou, dans le pire des cas, on peut endommager l'appareil de mesure. Voici deux questions supplémentaires qui vérifient la mesure correcte du courant et de la tension – mais dans un contexte un peu plus complexe.

---
<margin>
[picture:1003:a_strom_spannung_messung:Mesure de la puissance d'un amplificateur (PA)]
</margin>

L'une des questions concerne la mesure de la puissance d'un amplificateur (Power Amplifier, PA). Nous connaissons déjà la relation $P = U \cdot I$ : la puissance peut être déterminée en mesurant la tension et le courant, puis en multipliant les deux valeurs. Dans la figure [ref:a_strom_spannung_messung], l'alimentation électrique sous forme d'une alimentation secteur est connectée à gauche, l'amplificateur de puissance (PA) se trouve au milieu et un autre consommateur, l'émetteur-récepteur (TRX), est connecté à droite. Si nous voulons maintenant déterminer la puissance de l'amplificateur de puissance, seul le courant qui circule dans l'amplificateur de puissance peut être mesuré.

[question:AI101]

Pour l'autre question, rappelons-nous les règles selon lesquelles les voltmètres sont toujours connectés en parallèle et les ampèremètres toujours en série. Cela rend la question très facile à résoudre.

[question:AI102]

---

Dans ce qui suit, nous allons examiner quelques caractéristiques et termes liés à la mesure, souvent confondus ou assimilés :

- Résolution
- Précision de mesure
- Tolérance
- Erreur de mesure

---
<tip>
Considérons la *résolution* à l'aide de l'exemple d'une montre. Si la montre affiche les heures et les minutes, le temps peut être indiqué avec une précision d'une minute. Mais qu'il soit 13 heures 3 minutes et 10 secondes ou 13 heures 3 minutes et 59 secondes, cela ne peut pas être lu. *Une minute* est donc la *plus petite résolution* de la montre (de même, une montre avec une trotteuse a une résolution minimale d'une seconde).
</tip>

La *résolution* désigne le plus petit changement de la grandeur mesurée qu'un appareil peut encore afficher. Exemple : un multimètre avec une résolution de $\qty{0,1}{\volt}$ affichera la valeur $\qty{10,5}{\volt}$ aussi bien pour $\qty{10,51}{\volt}$ que pour $\qty{10,53}{\volt}$. La différence entre les deux valeurs est inférieure à la résolution. Un appareil avec une résolution de $\qty{0,01}{\volt}$ peut en revanche distinguer les deux valeurs. La résolution est généralement indiquée par le fabricant de l'appareil de mesure.

La *précision de mesure* d'un appareil décrit l'écart maximal autorisé entre la valeur affichée et la valeur réelle. Cet écart admissible est appelé *tolérance* et s'applique à la fois vers le haut et vers le bas, par exemple $\pm\qty{5}{\percent}$. L'écart réel est appelé *erreur de mesure*. Une règle empirique simple est la suivante : plus la plage de mesure qu'un appareil doit couvrir est grande, plus la précision de la mesure est généralement faible.

La précision de mesure dépend entre autres de la résistance interne de l'appareil de mesure, car celle-ci influence le résultat de la mesure.
Dans la section [sec:strom_spannung_messung_2], il est indiqué : un ampèremètre a une résistance interne très faible (idéalement $\qty{0}{\ohm}$), tandis qu'un voltmètre a une résistance interne très élevée (idéalement $\qty{\infty}{\ohm}$). Nous voulons maintenant examiner en plus dans quelle mesure nos appareils de mesure peuvent capter précisément la tension ou l'intensité du courant réellement présentes. La valeur mesurée affichée diffère en effet généralement de la valeur réelle – et cela est dû aux résistances internes non parfaites des appareils de mesure, qui influencent la mesure.

---

Examinons le schéma équivalent d'un voltmètre réel dans la figure [ref:a_reale_spannungsmessung] pour la question d'examen suivante. Outre l'ampèremètre idéal, un voltmètre réel contient une résistance connectée en parallèle, par exemple de $\qty{10}{\mega\ohm}$. Si cette résistance était infiniment grande, elle n'existerait pratiquement pas – et nous aurions un appareil de mesure idéal. Cela signifie cependant que lors d'une mesure de tension réelle, un petit courant circule toujours à travers cette résistance, ce qui influence notre résultat de mesure. Imaginons par exemple que nous voulions mesurer la tension aux bornes d'un diviseur de tension : la résistance interne de l'appareil de mesure charge légèrement le diviseur de tension, de sorte que nous ne mesurons pas exactement la tension qu'un appareil idéal afficherait.

<margin>
[picture:1004:a_reale_spannungsmessung:Schéma équivalent d'un voltmètre réel]
</margin>

---

Le comportement est similaire pour l'ampèremètre. Un ampèremètre réel se compose de l'ampèremètre proprement dit et d'une petite résistance connectée en série, aux bornes de laquelle une petite tension chute toujours. Si cette résistance était nulle, elle n'existerait pratiquement pas – et nous aurions à nouveau l'appareil de mesure idéal.

<margin>
[picture:1007:a_reale_strommessung:Schéma équivalent d'un ampèremètre réel]
</margin>

---

[question:AI104]

<tip>
Dans la question AI104, l'indication « Résolution minimale $\qty{100}{\micro\volt}$ » n'est pas importante. Elle peut être résolue uniquement à l'aide de la loi d'Ohm.
  
Dans la question AI103, les valeurs concrètes du courant et de la tension ne sont pas pertinentes pour la solution.

Ce sont deux beaux exemples du fait que toutes les valeurs données ne sont pas toujours nécessaires pour la solution.

</tip>

---

Qu'en est-il des caractéristiques calculées à partir des valeurs mesurées – comme la puissance dans notre exemple du début ($P = U \cdot I$) après une mesure de courant et de tension ? Les grandeurs mesurées individuelles comme le courant et la tension s'écartent chacune de la valeur réelle en raison d'erreurs de mesure, et ces écarts se propagent dans le calcul.

Examinons un exemple concret : supposons que nous voulions déterminer la puissance et mesurons pour cela une tension continue et un courant continu. Les deux appareils de mesure affichent des valeurs qui sont chacune inférieures de cinq pour cent. Il ne faut pas commettre l'erreur d'additionner simplement les écarts des mesures individuelles. La formule de puissance montre clairement que dans ce cas, les erreurs se multiplient. Examinons cela en détail :

$U_\text{Mesurée}=0,95 \cdot U_\text{Réelle} \qquad \text{et} \qquad I_\text{Mesuré}=0,95 \cdot I_\text{Réel}$

Nous calculons la puissance avec notre formule connue :

$P_\text{Mesurée}=U_\text{Mesurée} \cdot I_{Mesuré}$

Maintenant, nous substituons les valeurs réelles :

$P_\text{Mesurée} = 0,95 \cdot U_\text{Réelle} \cdot 0,95 \cdot I_\text{Réel} = 0,9025 \cdot U_\text{Réelle} \cdot I_\text{Réel}$

Cela signifie que la puissance mesurée est inférieure d'environ $\qty{9,75}{\percent}$ à la puissance réelle, car $1-0,9025 \equiv \qty{9,75}{\percent}$. Avec cette connaissance, la question d'examen suivante peut être résolue.

[question:AI103]
