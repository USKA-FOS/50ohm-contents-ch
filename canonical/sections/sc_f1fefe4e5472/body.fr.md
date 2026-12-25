[index:ORNI]

Pour la déclaration d'émission d'une installation de radioamateur, les distances de protection des personnes requises peuvent être déterminées par différentes méthodes. Outre le calcul en champ lointain décrit dans la section précédente, des mesures et des simulations sont également autorisées. Les valeurs limites habituelles pour cela ont déjà été présentées dans les sections [sec:personenschutzabstand_2] et [sec:personenschutzabstand_grenzwerte].

Puisque les mesures et les simulations sont difficiles à interroger de manière significative dans un examen écrit, les questions d'examen suivantes se limitent aux calculs utilisant la formule d'approximation. Pour toutes les tâches, la condition requise $d > \frac{\lambda}{2\pi}$ est remplie. La vérification de cette condition a déjà été traitée dans les questions des sections [sec:naeherungsformel_1] et [sec:naeherungsformel_2]. Essayez maintenant de résoudre les tâches suivantes à l'aide de la formule d'approximation de la section précédente.

<law>
Les prescriptions légales de l'ordonnance sur la protection contre les rayonnements non ionisants (**ORNI**) sont traitées dans la section [sec:effektive_strahlungsleistung_erp_1].
</law>

<attention>
**Ne pas confondre puissance de l'émetteur, ERP et EIRP**

Puissance de l'émetteur $P_\mathrm{S}$ : la puissance à la sortie du transceiver. Tous les calculs partent de celle-ci.

Pertes de câble $a$ : l'atténuation entre l'émetteur et l'antenne en dB (recueil de formules de l'OFCOM).

ERP :

$P_\mathrm{ERP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a}{\qty{10}{\dB}}}$

avec le gain en dBd, c'est-à-dire par rapport au dipôle demi-onde.

EIRP :

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_i - a}{\qty{10}{\dB}}}$

avec le gain en dBi, c'est-à-dire par rapport au radiateur sphérique.

Il en découle

$P_\mathrm{EIRP} = P_\mathrm{ERP} \cdot 1,64$

(+2,15 dB)
</attention>

[question:AK106]
[question:AK108]
[question:AK109]
[question:AK110]
[question:AK111]
[question:AK112]

<indepth>
**Influence du procédé de modulation**

Lors du calcul de la distance de protection des personnes, la puissance d'émission pertinente pour le procédé de modulation utilisé doit être prise en compte. La puissance de crête pendant la modulation (PEP) ne correspond pas à la puissance d'émission moyenne pour tous les procédés de modulation.

Pour le RTTY et la FM, le calcul peut être effectué avec la puissance d'émission totale indiquée. Pour d'autres modes de fonctionnement, une conversion peut être nécessaire.

Pour la Suisse, les exigences en vigueur de l'ordonnance sur la protection contre les rayonnements non ionisants (ORNI) sont déterminantes. Le calcul doit garantir que les valeurs limites d’immission correspondantes sont respectées.
</indepth>

[question:AK107]

Pour les trois questions suivantes, la procédure est plus ou moins la même. Pour le calcul de l'intensité de champ électrique $E$, la puissance au point d'alimentation de l'antenne, le facteur de gain et la distance sont nécessaires.

[question:AK113]
[question:AK114]
[question:AK115]
