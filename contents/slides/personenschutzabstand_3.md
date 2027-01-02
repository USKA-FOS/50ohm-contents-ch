## Impédance d’onde et intensités de champ
* Impédance d’onde dans le vide :
* $Z_{F0} = \sqrt{\dfrac{\mu_0}{\varepsilon_0}}$
* $\mu_0$ est la perméabilité du vide, $\varepsilon_0$ la permittivité du vide  
* Dans le champ lointain, on a : $E = Z_{F0} \cdot H$ avec $Z_{F0} \approx \qty{377}{\ohm}$  

---

* Dans un milieu (par ex. l’air), on a :
* $Z_{F} = \sqrt{\dfrac{\mu}{\varepsilon}}$
* Les intensités des champs électrique et magnétique dépendent de l’impédance caractéristique du milieu

---
[question:AK102]

---
### Puissance au point d’alimentation de l’antenne

* La puissance d’entrée de l’antenne résulte de la puissance d’émission moins l’atténuation du câble  
* Les pertes de câble sont prises en compte comme facteur d’atténuation (par ex. $\qty{10}{\dB}$ → $\num{0,1}$)  
* Formule : $P_{Ant} = D \cdot P_{Sender}$

---
[question:AK104]

---
## Validité de la formule approchée

* La formule approchée n’est valable qu’en dehors du champ proche réactif :  

<fragment>
$d > \dfrac{\lambda}{2\pi}$  
</fragment>

---

[question:AK107]

--- style="font-size: smaller;"
#### Démarche de résolution
<left>
* donné : $g_d = \qty{6}{\dBd}$
* donné : $E = \qty{28}{\volt\per\meter}$
</left>
<right>
* donné : $d = \qty{5}{\meter}$
* recherché : $P_S$
</right>

<fragment>
<left>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{d}\\ \Rightarrow P_\text{EIRP} &= \frac{(E \cdot d)^2}{\qty{30}{\ohm}}\\ &= \frac{(\qty{28}{\volt\per\meter} \cdot \qty{5}{\meter})^2}{\qty{30}{\ohm}}\\ &\approx \qty{653}{\watt}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}P_\text{EIRP} &= P_S \cdot 10^{\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ \Rightarrow P_S &= \frac{P_\text{EIRP}}{10^{\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}}\\ &= \frac{\qty{653}{\watt}}{10^{\frac{\qty{6}{\dBd} - \qty{0}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}}\\ &\approx \frac{\qty{653}{\watt}}{6,53}\\ &= \qty{100}{\watt}\end{split}$
</right>
</fragment>

---

[question:AK113]

--- style="font-size: smaller;"
#### Démarche de résolution
<left>
* donné : $g_i = \qty{12,15}{\dBi}$
* donné : $P_A = \qty{250}{\watt}$
</left>
<right>
* donné : $d = \qty{30}{\meter}$
* recherché : $E$
</right>

<fragment>
<left>
$\begin{split}G_i &= 10^{\frac{g_i}{\qty{10}{\dB}}}\\ &= 10^{\frac{\qty{12,15}{\dBi}}{\qty{10}{\dB}}}\\ &\approx 16,4\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_A \cdot G_i}}{d}\\ &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{250}{\watt} \cdot 16,4}}{\qty{30}{\meter}}\\ &\approx \frac{\qty{350}{\volt}}{\qty{30}{\meter}}\\ &\approx \qty{11,7}{\volt\per\meter}\end{split}$
</right>
</fragment>

---

[question:AK114]

--- style="font-size: smaller;"
#### Démarche de résolution
* donné : dipôle, $P_A = \qty{10}{\watt}$
* donné : $d = \qty{10}{\meter}$
* recherché : $E$

<fragment>
<left>
$\begin{split}P_\text{EIRP} &= P_A \cdot 1,64\\ &= \qty{10}{\watt} \cdot 1,64\\ &= \qty{16,4}{\watt}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{d}\\ &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{16,4}{\watt}}}{\qty{10}{\meter}}\\ &\approx \frac{\qty{22,2}{\volt}}{\qty{10}{\meter}}\\ &\approx \qty{2,2}{\volt\per\meter}\end{split}$
</right>
</fragment>

---

[question:AK115]

--- style="font-size: smaller;"
#### Démarche de résolution
* donné : $P_\text{ERP} = \qty{100}{\watt}$
* donné : $d = \qty{100}{\meter}$
* recherché : $E$

<fragment>
<left>
$\begin{split}P_\text{EIRP} &= P_\text{ERP} \cdot 1,64\\ &= \qty{100}{\watt} \cdot 1,64\\ &= \qty{164}{\watt}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{d}\\ &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{164}{\watt}}}{\qty{100}{\meter}}\\ &\approx \qty{0,7}{\volt\per\meter}\end{split}$
</right>
</fragment>
