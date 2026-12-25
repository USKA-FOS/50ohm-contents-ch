Pour calculer la distance de sécurité, il existe une formule approchée. Nous la trouvons dans le recueil de formules : 

$ E = \frac{\sqrt{\qty{30}{\ohm}\cdot P_\text{EIRP}}}{d} $

On peut la réarranger rapidement pour obtenir la distance de sécurité $d$ : 

$ d = \frac{\sqrt{\qty{30}{\ohm}\cdot P_\text{EIRP}}}{E} $

Le recueil de formules comporte également une remarque indiquant que la formule ci-dessus n'est valable qu'en dehors du champ proche réactif, c'est-à-dire dans le champ proche rayonnant et dans le champ lointain, à partir de $ d > \frac{\lambda}{2\pi} $.

Cela s'explique par le fait que ce n'est que dans le champ lointain que le champ électrique et le champ magnétique présentent une relation de phase fixe et constante l'un par rapport à l'autre. Dans le champ proche réactif, en revanche, des surintensités locales importantes peuvent survenir aussi bien pour le champ électrique que pour le champ magnétique. Ces effets ne peuvent pas être capturés de manière fiable par les formules approchées pour le champ lointain. Pour les calculs dans le champ proche réactif, c'est-à-dire pour des distances $d \le \frac{\lambda}{2\pi}$, des simulations numériques sont donc généralement nécessaires, par exemple avec [EZNEC](https://www.eznec.com/) ou [Grasp/TICRA Student-Edition](https://www.ticra.com/software/ticra-tools-student-edition/). Ces programmes de simulation peuvent également calculer le champ lointain. La manipulation de simulateurs numériques n'est pas pertinente pour l'examen ; elle peut toutefois prendre de l'importance plus tard dans la pratique pour l'évaluation d'antennes. La formule approchée fournit, avec des restrictions (pas pour les antennes magnétiques, pas pour les antennes très courtes), des résultats utilisables également dans le champ proche rayonnant.

<indepth>
Le champ lointain d'une source de rayonnement est la région où les vecteurs de l'intensité de champ électrique ($E$) et de l'intensité de champ magnétique ($H$) sont perpendiculaires entre eux et ne présentent pas de différence de phase. 

La limite entre le champ lointain et le champ proche dépend principalement de la longueur d’onde.

Le champ proche se subdivise en champ proche *réactif* et champ proche *rayonnant*. Pratiquement, dans le champ proche rayonnant, la formule pour le champ lointain peut néanmoins être utilisée. Cela s'explique par le fait que la formule approchée fournit ici des estimations très conservatrices, c'est-à-dire que les intensités de champ réelles sont inférieures à celles calculées. On est du côté sûr. 
  
Avec la formule $ d > \frac{\lambda}{2\pi} $, nous nous assurons donc d'être en dehors du *champ proche réactif*.

L'USKA soutient ses membres dans l'établissement d'une déclaration d'émission concrète pour leur propre station de radioamateur :
La marche à suivre est décrite dans le [Guide pour la déclaration d'émission pour les installations de radioamateur](https://uska.ch/de/download/wegleitung-d-08-03-02-rev-a-1/).
La manière de calculer l'intensité de champ est montrée dans le [calcul des immissions de l'USKA](https://uska.ch/de/download/immissionsberechnung-d-08-02-03-rev-a/).
Pour le calcul proprement dit, des programmes et des tableaux Excel sont disponibles dans l'espace membres sous [Calcul d'émission](https://uska.ch/de/mitglieder/antennen/emissions-berechnung/) (réservé aux membres de l'USKA).

[Devenez membre de l'USKA dès maintenant !](https://uska.ch/de/uska-beitreten/)

% Source allemande éloignée : [Erläuterungen zur BEMFV](https://50ohm.de/ebemfv)
</indepth>

%TODO Applet à créer : https://www.leifiphysik.de/elektrizitaetslehre/elektromagnetische-wellen/versuche/dipolstrahlung-animation

La question suivante vise cette situation :

[question:EK105]

Pour $\qty{3,5}{\mega\hertz}$, le champ proche rayonnant ne commence qu'à $\qty{13,64}{\meter}$.

$\begin{split} d &> \frac{\lambda}{2 \cdot \pi}\\ d &> \frac{\qty{85,7}{\meter}}{2 \cdot \pi}\\ d &> \qty{13,64}{\meter}\end{split}$
 
La distance déterminée de $\qty{3,65}{\meter}$ se situe clairement dans le champ proche réactif et est donc invalide. Au lieu de la formule approchée pour le champ lointain, une autre méthode doit être choisie. Des mesures des composantes des champs E et H, des simulations ou des calculs en champ proche sont possibles.

Pour pouvoir répondre à la question suivante, il faut calculer où commence le champ proche rayonnant pour la bande des $\qty{160}{\meter}$ et celle des $\qty{80}{\meter}$.

[question:EK106]

Pour $\qty{160}{\meter}$ : $d > \frac{\qty{160}{\meter}}{2\pi} = \qty{25,5}{\meter}$
 
Pour $\qty{80}{\meter}$ : $d > \frac{\qty{80}{\meter}}{2\pi} = \qty{12,7}{\meter}$

Le calcul est invalide si la distance pour $\qty{160}{\meter}$ est inférieure à $\qty{25,5}{\meter}$ et pour $\qty{80}{\meter}$ inférieure à $\qty{12,7}{\meter}$.

%%%%

Dans la question suivante, il faut maintenant calculer pour la première fois une distance de sécurité correcte. 

[question:EK108]

Nous devons d'abord calculer la puissance rayonnée en $P_\textrm{EIRP}$. De plus, nous remarquons que le gain d'antenne est indiqué en $\unit{\dBd}$. Pour cela, nous utilisons à nouveau la formule du recueil de formules :

$P_\text{EIRP} = P_\text{Sender} \cdot 10^{\frac{g_d-a+\qty{2,15}{\dB}}{\qty{10}{\dB}}} = \qty{100}{\watt} \cdot 10^{\frac{\qty{7,5}{\dBd}-\qty{1,5}{\dB}+\qty{2,15}{\dB}}{\qty{10}{\dB}}} \approx \qty{653}{\watt}$

La somme des gains et des atténuations de l'ensemble du système d'antenne est le gain d'antenne de $\qty{7,5}{\dBd}$, moins l'atténuation du câble de $\qty{1,5}{\dB}$ et plus le gain de $\qty{2,15}{\dBi}$ pour le radiateur isotrope (le gain d'antenne se réfère au dipôle).

Alternativement, comme dans les sections précédentes, nous pouvons déterminer les facteurs respectifs pour les gains et l'atténuation.
$\qty{7,5}{\dB} - \qty{1,5}{\dB} = \qty{6}{\dB}$, ce qui correspond à un facteur de $\num{4}$. Le facteur pour $\qty{2,15}{\dBi}$ est $\num{1,64}$.

$P_\textrm{EIRP} = \qty{100}{\watt} \cdot 4 \cdot 1,64 = \qty{656}{\watt}$

---

Les résultats des deux méthodes de calcul devraient normalement être identiques. Ils diffèrent cependant légèrement. C'est le résultat d'arrondis sur les deux facteurs. La puissance calculée avec arrondi est toutefois suffisamment précise pour résoudre correctement la question. Nous insérons donc cette valeur dans la formule de distance :

$ d = \frac{\sqrt{\qty{30}{\ohm}\cdot P_\text{EIRP}}}{E} = \frac{\sqrt{\qty{30}{\ohm}\cdot \qty{656}{\watt}}}{\qty{28}{\volt\per\meter}} \approx \qty{5}{\meter}  $

La distance de sécurité de $\qty{5}{\meter}$ a été déterminée avec la formule pour le champ lointain. Elle n'est donc valable que si elle se situe en dehors du champ proche réactif. Cela peut être vérifié rapidement comme ci-dessus.

$\begin{split} d &> \frac{\lambda}{2\pi}\\ d &> \frac{\qty{10}{\meter}}{2\pi}\\ d &> \qty{1,6}{\meter} \end{split}$

La distance de sécurité calculée de $\qty{5}{\meter}$ est supérieure à $\qty{1,6}{\meter}$ et se situe en dehors du champ proche réactif. Le calcul est donc valide. La bonne réponse est $\qty{5}{\meter}$.

<indepth>
Dans le tableau de la section [sec:dezibel_1], pour $\qty{6}{\dB}$, un facteur de $\num{4}$ est indiqué. Il s'agit d'une valeur arrondie et vaut en réalité $\num{3,981071706}$. C'est pourquoi il y a une erreur d'arrondi.
</indepth>

<tip>
La déclaration d'émission n'a pas besoin d'être soumise ; elle doit cependant pouvoir être présentée en cas de besoin, par exemple à la demande de l'autorité ou pour une demande de permis de construire.
</tip>
