Pour les signaux de courant alternatif sinusoïdaux, la puissance est calculée à partir des valeurs efficaces du courant et de la tension. On ne peut donc pas simplement utiliser la tension crête à crête $U_\text{SS}$ ou la tension de crête $\hat{U}$ à la place.

<margin>
[picture:834:a_wechselstrom_leistung:Valeurs efficaces pour le calcul de la puissance]
</margin>

Ainsi, le calcul de la puissance donne
$P_\text{Wechselstrom} = U_\text{eff} \cdot I_\text{eff} = \dfrac{{U_\text{eff}}^2}{R} = I_\text{eff}^2 \cdot R$


Pour les signaux sinusoïdaux, on a également :

$U_\text{eff} = \dfrac {\hat{U}} {\sqrt{2}} = \dfrac {U_\text{SS}} {2 \cdot \sqrt{2}}$ 
$I_\text{eff} = \dfrac {\hat{I}} {\sqrt{2}} = \dfrac {I_\text{SS}} {2 \cdot \sqrt{2}}$ 

En conséquence, pour les signaux sinusoïdaux, on obtient les relations suivantes, qui permettent également de calculer avec les valeurs de crête et les valeurs crête à crête :

$\begin{split} P_\text{Wechselstrom} &=  U_\text{eff} \cdot I_\text{eff} \\ &= \frac{\hat{U}\cdot\hat{I}}{\sqrt{2}\cdot\sqrt{2}} = \frac{\hat{U} \cdot \hat{I}}{2} \\ &= \frac{U_\text{eff}^2}{R} = \left(\frac{\hat{U}}{\sqrt{2}}\right)^2 \cdot \frac{1}{R} = \frac{\hat{U}^2}{2 \cdot R} \\ &= I_\text{eff}^2 \cdot R = \left(\frac{\hat{I}}{\sqrt{2}}\right)^2 \cdot R = \frac{\hat{I}^2\cdot R}{2} \end{split}$

La question suivante peut être résolue très facilement avec ces considérations ($I_\mathrm{max}$ n'est qu'une autre désignation pour $\hat{I}$) :

[question:AB301]

Dans le domaine du radioamateur, nous avons affaire à des tensions de fréquences différentes (par exemple kilo- ou gigahertz) et de formes d'onde différentes (tension carrée, tension sinusoïdale, tension continue). Celles-ci peuvent également être déformées et ne pas se présenter, par exemple, comme une tension sinusoïdale pure. Ces différentes tensions génèrent des courants électriques différents dans un circuit. En principe, il faudrait différents appareils pour pouvoir mesurer cette large gamme de courants électriques avec une précision de mesure raisonnable.

Dans le domaine du radioamateur, on utilise donc souvent un *convertisseur thermique*.
On exploite ici le fait que le flux de courant chauffe le fil conducteur (cf. résistance des fils). Plus le courant qui circule est important, plus le fil devient chaud. L'échauffement est donc proportionnel au carré de l'intensité du courant. Le convertisseur thermique mesure cet échauffement et l'affiche sous forme d'intensité du courant. Il est à noter qu'avec cette méthode de mesure, nous obtenons la *valeur efficace* de l'intensité du courant. L'avantage est que l'intensité du courant peut être déterminée de manière presque *indépendante* de la forme d'onde ou de la fréquence. Le convertisseur thermique peut ainsi couvrir une large gamme de signaux.

[question:AI105]
