## Explication

Une résistance de décharge de forte valeur ohmique sert à décharger de manière contrôlée les condensateurs d'alimentation secteur. Elle limite le courant de décharge et réduit ainsi le risque de formation d'arc électrique, d'endommagement des composants ainsi que de danger électrique.

### Pourquoi une résistance de forte valeur ohmique ?

Lors de la décharge d'un condensateur, le courant circule via la résistance de décharge $R$. Celle-ci est dimensionnée de sorte que :

* le courant initial reste limité :

    $I_0 = \frac{U_0}{R}$

* aucune pointe de courant dangereusement élevée ne se produise,
* aucune formation d'arc électrique ne se crée,
* les composants et les pistes soient protégés contre la surcharge,
* la décharge s'effectue néanmoins dans un délai pratique.

Une résistance de faible valeur ohmique ou un court-circuit conduirait en revanche à :

* des courants initiaux très élevés,
* des dommages possibles au condensateur et aux pistes,
* des pointes de courant et de tension non contrôlées,
* un risque accru d'incendie et de blessure.

### Pourquoi la puissance de la résistance doit-elle être suffisante ?

L'énergie stockée dans le condensateur est de :

$E = \frac{1}{2} \cdot C \cdot {U_0}^2$

Celle-ci est entièrement convertie en chaleur dans la résistance lors de la décharge.

La puissance dissipée initiale est de :

$P_0 = \frac{{U_0}^2}{R}$

Pour $R = \qty{100}{\kilo\Ohm}$ et $U_0 = \qty{400}{\volt}$, on obtient ainsi une puissance de $P_0 = \qty{1,6}{\watt}$.

Par conséquent, la résistance doit :

* avoir une puissance nominale suffisante,
* pouvoir être surchargée brièvement (fonctionnement en impulsion),
* être dimensionnée thermiquement de manière sûre pour éviter la surchauffe.
