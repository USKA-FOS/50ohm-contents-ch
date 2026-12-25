[index:NISV]

Pour la déclaration d’émission d’une installation de radioamateur, les distances de protection des personnes requises peuvent être déterminées par différentes méthodes. Outre le calcul en champ lointain décrit dans la section précédente, des mesures et des simulations sont également autorisées. Les valeurs limites usuelles pour cela ont déjà été présentées dans les sections [sec:personenschutzabstand_2] et [sec:personenschutzabstand_grenzwerte].

Puisque les mesures et les simulations sont difficiles à interroger de manière significative dans un examen écrit, les questions d’examen suivantes se limitent aux calculs avec la formule d’approximation. Pour tous les exercices, la condition requise $d > \frac{\lambda}{2\pi}$ est remplie. La vérification de cette condition a déjà été traitée dans les questions des sections [sec:naeherungsformel_1] et [sec:naeherungsformel_2]. Essayez maintenant de résoudre les exercices suivants à l’aide de la formule d’approximation de la section précédente.

<law>
Les prescriptions légales de l’ordonnance sur la protection contre les rayonnements non ionisants (**ORNI**) sont traitées dans la section [sec:effektive_strahlungsleistung_erp_1].
</law>

<attention>
**Ne pas confondre puissance d’émission, ERP et EIRP**

Puissance d’émission $P_\mathrm{S}$ : la puissance à la sortie de l’émetteur. Si un étage final est utilisé, sa puissance de sortie compte.

Pertes de câble $a$ : l’atténuation entre l’émetteur et l’antenne en dB (recueil de formules de l’OFCOM).

ERP :

$P_\mathrm{ERP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a}{\qty{10}{\dB}}}$

avec le gain en dBd, c’est-à-dire par rapport au dipôle demi-onde.

EIRP :

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_i - a}{\qty{10}{\dB}}}$

avec le gain en dBi, c’est-à-dire par rapport au radiateur sphérique.

Il en découle

$P_\mathrm{EIRP} = P_\mathrm{ERP} \cdot 1,64$

(+2,15 dB)
</attention>

<indepth>
**Influence du mode de modulation**

Pour les fréquences dans les exercices suivants, la puissance moyenne sur 6 minutes est déterminante (voir section [sec:personenschutzabstand_grenzwerte]). Pour le RTTY et la FM, la puissance est constante pendant l’émission, donc dans les exercices suivants nous calculons avec la pleine puissance d’émission. Pour la SSB et la CW, la puissance moyenne est inférieure à la puissance de crête (PEP).
</indepth>

[question:AK106]
[question:AK108]
[question:AK109]
[question:AK110]
[question:AK111]
[question:AK112]

[question:AK107]

Pour les trois questions suivantes, l’intensité du champ électrique est recherchée. Déterminez d’abord la puissance rayonnée EIRP et insérez-la avec la distance dans la formule d’approximation. Pour AK113 et AK114, vous calculez l’EIRP à partir de la puissance d’émission et du gain d’antenne, pour AK115 à partir de l’ERP donnée.

[question:AK113]
[question:AK114]
[question:AK115]
