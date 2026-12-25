Outre les accumulateurs au plomb (Pb) et nickel-hydrure métallique (NiMH) bien connus, nous utilisons de plus en plus dans la technique radio, par exemple pour les opérations portables, des accumulateurs lithium-fer-phosphate (LiFePO4). Examinons d'abord un accumulateur et ses inscriptions sur la figure [ref:a_akku_lifepo4].

<margin>
[photo:175:a_akku_lifepo4:LiFePO4]
</margin>

<indepth>
* Capacité : $\qty{4200}{\milli\ampere\hour}$
* Tension : 4S1P / $\qty{13,2}{\volt}$
% * Décharge : 30C Constant / 40C Burst
% * Connecteur d'équilibrage : JST-XH
% * Connecteur de décharge : $\qty{5.5}{\milli\meter}$ connecteur à boule

Les caractéristiques les plus importantes pour nous sont la tension nominale $\qty{13,2}{\volt}$ et le schéma de connexion 4S1P. Cela signifie : 4 cellules sont connectées en série (4S), et il n'y a qu'une seule branche de ce type (1P). Habituellement, les cellules LiFePO4 ont une tension nominale de $\qty{3,2}{\volt}$ à $\qty{3,3}{\volt}$. Ainsi, on obtient $\qty{3,3}{\volt} \cdot 4 = \qty{13,2}{\volt}$.

Pour un accumulateur 4S2P, il y a au total 8 cellules installées : 4 cellules en série chacune, et deux de ces branches sont connectées en parallèle. Cela donne une tension de $\qty{13,2}{\volt}$, mais une capacité de $\qty{8400}{\milli\ampere\hour}$.

</indepth>

Pour l'accumulateur exemple, $\qty{4200}{\milli\ampere\hour}$ sont indiqués comme capacité nominale. La capacité nominale de l'accumulateur $Q$ est aussi appelée charge et est indiquée en $\unit{\ampere\hour}$ ou $\unit{\milli\ampere\hour}$.

Pour notre accumulateur exemple, cela correspond à $\qty{4,2}{\ampere\hour}$. Cela signifierait théoriquement que nous pouvons décharger notre accumulateur pendant $\qty{1}{\hour}$ avec $\qty{4,2}{\ampere}$ ou pendant $\qty{2}{\hour}$ avec $\qty{2,1}{\ampere}$, etc. Ceci est décrit par la formule :

$t=\frac{Q}{I}$

$t=\frac{\qty{4,2}{\ampere\hour}}{\qty{4,2}{\ampere}} = \qty{1}{\hour}$

[question:AB210]

Maintenant, nous voulons aussi savoir quelle quantité d'énergie électrique est stockée dans l'accumulateur. L'énergie ($\unit{\watt\hour}$) est la charge $Q$ ($\unit{\ampere\hour}$) de l'accumulateur multipliée par la tension totale $U$ en volt.

$\qty{1}{\watt\hour} = \qty{1}{\ampere\hour} \cdot \qty{1}{\volt}$

Pour notre exemple, nous calculons $\qty{4,2}{\ampere\hour} \cdot \qty{13,2}{\volt} = \qty{55,44}{\watt\hour}$ comme énergie stockée.

[question:AB501]

%La décharge de cet accumulateur peut se faire avec un courant de décharge constant de "30 C". Cela signifie que l'accumulateur peut être déchargé à 30 $\cdot$ capacité $Q$.
%
%Courant de décharge : $I = 30 \cdot \qty{4200}{\milli\ampere} = \qty{126}{\ampere}$
%
%Cependant, ce n'est qu'une valeur théoriquement possible, car notre accumulateur serait ainsi déchargé en $\qty{120}{\second}$. La section des câbles doit également être prise en compte.
%

Pour les accumulateurs connectés en série, comme sur la figure [ref:a_akku_4S1P], les tensions s'additionnent et la capacité reste la même.
Pour le montage en parallèle, comme sur la figure [ref:a_akku_4S2P], la tension reste la même et les capacités s'additionnent.

<margin>
% TODO Image connexion en série disponible chez DG1HXJ en .tex
[photo:176:a_akku_4S1P:Connexion en série]
</margin>

<margin>
% TODO Image connexion en parallèle disponible chez DG1HXJ en .tex
[photo:177:a_akku_4S2P:Montage en parallèle]
</margin>

<attention>
Notez lors de l'utilisation d'un accumulateur LiFePO4 connecté en 4S1P que des tensions entre $\qty{10}{\volt}$ et $\qty{14,4}{\volt}$ peuvent être présentes. Tous les appareils radio ne peuvent pas fonctionner avec ces tensions. Il est également important de ne connecter ensemble que des cellules/accumulateurs ayant les mêmes caractéristiques, car les cellules s'influencent mutuellement et pourraient sinon être endommagées. En particulier avec les accumulateurs au lithium actuels, il est judicieux d'installer un dispositif de surveillance (balancer, moniteur de batterie). Celui-ci assure, entre autres, l'équilibrage nécessaire des tensions des cellules et une charge optimale.
</attention>

---


% Dans la fig. [ref:a_akku_lifepo4_anschluss]
% TODO Image encadré connexion accumulateur disponible chez DG1HXJ en .tex
%<margin>
%[photo:178:a_akku_lifepo4_anschluss:Connexions LiFePO4]
%</margin>

Pour résoudre la question suivante, il faut savoir que la tension totale correspond à la somme des tensions des cellules. La charge totale correspond quant à elle à la charge d'une cellule.

[question:AB209]

Pour la question suivante, il faut d'abord déterminer la quantité de charge extractible de $\qty{90}{\percent}$.
Le temps de décharge $t$ résulte de : $t=\frac{Q}{I}$

[question:AB211]
