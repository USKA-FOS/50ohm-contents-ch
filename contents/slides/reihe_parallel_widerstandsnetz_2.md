## Lois des mailles et des nœuds

*Loi des mailles* : Dans toute boucle fermée (maille), la somme des tensions est égale à zéro.
*Loi des nœuds* : En tout nœud, la somme des courants entrants est égale à la somme des courants sortants.

<note>
Lois de Kirchhoff
</note>
---
[question:AD106]

--- style="font-size: smaller;"
#### Démarche de résolution
* donné : $R_1 = R_2 = R_3 = \qty{10}{\kilo\ohm}$
* donné : $I_3 = \qty{1}{\milli\ampere}$
* car $R_2 = R_3$ : $I_2 = I_3 = \qty{1}{\milli\ampere}$
* cherché : $U$

<fragment>
$\small R_{\mathrm{ges}} = R_1 + \frac{R_2 \cdot R_3}{R_2 + R_3} = \qty{10}{\kilo\ohm} + \frac{\qty{10}{\kilo\ohm} \cdot \qty{10}{\kilo\ohm}}{\qty{10}{\kilo\ohm} + \qty{10}{\kilo\ohm}} = \qty{15}{\kilo\ohm}$
</fragment>
<fragment>
$I = I_2 + I_3 = \qty{1}{\milli\ampere} + \qty{1}{\milli\ampere} = \qty{2}{\milli\ampere}$
</fragment>
<fragment>
$U = R_{\mathrm{ges}} \cdot I = \qty{15}{\kilo\ohm} \cdot \qty{2}{\milli\ampere} = \qty{30}{\volt}$
</fragment>

---
[question:AD107]
--- style="font-size: smaller;"

#### Démarche de résolution
* donné : $R_1 = R_2 = R_3 = \qty{10}{\kilo\ohm}$
* donné : $U=\qty{15}{\volt}$
* cherché : $I_3$

<fragment>
$\begin{split}R_{\mathrm{ges}} &= R_1 + \frac{R_2 \cdot R_3}{R_2 + R_3}\\ &= \qty{10}{\kilo\ohm} + \frac{\qty{10}{\kilo\ohm} \cdot \qty{10}{\kilo\ohm}}{\qty{10}{\kilo\ohm} + \qty{10}{\kilo\ohm}} = \qty{15}{\kilo\ohm}\end{split}$
</fragment>

<fragment>
$\begin{split}\frac{U_3}{U} = \frac{R_2 \parallel R_3}{R_{\mathrm{ges}}} \Rightarrow U_3 &= \frac{R_2 \parallel R_3}{R_{\mathrm{ges}}} \cdot U\\ &= \frac{\qty{5}{\kilo\ohm}}{\qty{15}{\kilo\ohm}} \cdot \qty{15}{\volt} = \qty{5}{\volt}\end{split}$
</fragment>

<fragment>
$I_3 = \frac{U_3}{R_3} = \frac{\qty{5}{\volt}}{\qty{10}{\kilo\ohm}} = \qty{0,5}{\milli\ampere}$
</fragment>

---
[question:AD108]
---
#### Démarche de résolution
* donné : $R_1 = R_2 = R_3 = \qty{10}{\kilo\ohm}$
* donné : $U=\qty{15}{\volt}$
* cherché : $P_2$

<fragment>
$\begin{split} \frac{U_2}{U} = \frac{R_2 \parallel R_3}{R_{\mathrm{ges}}} \Rightarrow U_2 &= \frac{R_2 \parallel R_3}{R_{\mathrm{ges}}} \cdot U\\ &= \frac{\qty{5}{\kilo\ohm}}{\qty{15}{\kilo\ohm}} \cdot \qty{15}{\volt} = \qty{5}{\volt} \end{split}$
</fragment>

<fragment>
$P_2 = \frac{U_2^2}{R_2} = \frac{(\qty{5}{\volt})^2}{\qty{10}{\kilo\ohm}} = \qty{2,5}{\milli\watt}$
</fragment>
---
[question:AD109]
--- style="font-size: 0.7em;"
#### Démarche de résolution

<left>
* donné : $R = \qtyrange{0}{1}{\kilo\ohm}$
* donné : $R_1 = \qty{200}{\ohm}$
* donné : $R_2 = \qty{100}{\ohm}$
* donné : $R_3 = \qty{200}{\ohm}$
</left>

<right>
$R_{\mathrm{ges}} = R_1 + \frac{R_2 \cdot (R_3 + R)}{R_2 + (R_3 + R)}$
</right>

<fragment>
Pour $R = \qty{0}{\ohm}$ :
$R_{\mathrm{ges}} = \qty{200}{\ohm} + \frac{\qty{100}{\ohm} \cdot (\qty{200}{\ohm} + \qty{0}{\ohm})}{\qty{100}{\ohm} + \qty{200}{\ohm} + \qty{0}{\ohm}} \approx \qty{267}{\ohm}$
</fragment>

<fragment>
Pour $R = \qty{1}{\kilo\ohm}$ :
$R_{\mathrm{ges}} = \qty{200}{\ohm} + \frac{\qty{100}{\ohm} \cdot (\qty{200}{\ohm} + \qty{1}{\kilo\ohm})}{\qty{100}{\ohm} + \qty{200}{\ohm} +\qty{1}{\kilo\ohm}} \approx \qty{292}{\ohm}$
</fragment>

---
[question:AD110]
---
#### Démarche de résolution
* donné : $R_1 = R_3 = \qty{2,2}{\kilo\ohm}$
* donné : $R_2 = R_4 = \qty{220}{\ohm}$
* cherché : $R_{\mathrm{ges}}$

<fragment>
$R_1 || R_3 + R_2 || R_4 = \qty{1100}{\ohm} + \qty{110}{\ohm} = \qty{1210}{\ohm}$
</fragment>
---
[question:AD114]
--- style="font-size: 0.7em;"
#### Démarche de résolution
* donné : $R_1 = \qty{10}{\kilo\ohm}$
* donné : $R_2 = \qty{2,2}{\kilo\ohm}$
* donné : $R_L = \qty{8,2}{\kilo\ohm}$
* donné : $U_B = \qty{12}{\volt}$
* cherché : $U_2$

<fragment>
$\frac{U_2}{U_B} = \frac{R_2 \parallel R_L}{R_{\mathrm{ges}}}$
$R_2 \parallel R_L = \frac{R_2 \cdot R_L}{R_2 + R_L} = \frac{\qty{2,2}{\kilo\ohm} \cdot \qty{8,2}{\kilo\ohm}}{\qty{2,2}{\kilo\ohm} + \qty{8,2}{\kilo\ohm}} = \qty{1,74}{\kilo\ohm}$
$R_{\mathrm{ges}} = R_1 + R_2 \parallel R_L = \qty{10}{\kilo\ohm} + \qty{1,74}{\kilo\ohm} = \qty{11,74}{\kilo\ohm}$
</fragment>
<fragment>
$U_2 = \frac{R_2 \parallel R_L}{R_{\mathrm{ges}}} \cdot U_B = \frac{\qty{1,74}{\kilo\ohm}}{\qty{11,74}{\kilo\ohm}} \cdot \qty{12}{\volt} \approx \qty{1,8}{\volt}$
</fragment>
