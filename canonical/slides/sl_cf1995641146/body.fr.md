## Distance de sécurité : calcul en champ lointain (sans atténuation du câble)

* Pour les installations de radioamateurisme fixes, la distance de sécurité est déterminée à l'aide de la formule du champ lointain

<fragment>
$d=\dfrac{\sqrt{\qty{30}{\ohm}\cdot P_A\cdot G_i}}{E}$
</fragment>

---

[question:AK106]

--- style="font-size: smaller;"
#### Méthode de résolution
<left>
* donné : $E = \qty{28}{\volt\per\meter}$
* donné : $P_S = P_A = \qty{100}{\watt}$
</left>
<right>
* donné : $G_i = 1,64$
* recherché : $d$
</right>

<fragment>
<left>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_A \cdot G_i}}{d}\\ \Rightarrow d &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_A \cdot G_i}}{E}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}d &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{100}{\watt} \cdot 1,64}}{\qty{28}{\volt\per\meter}}\\ &\approx \qty{2,5}{\meter}\end{split}$
</right>
</fragment>

---
## Distance de sécurité : prise en compte de l'atténuation du câble
* On calcule d'abord la puissance isotrope rayonnée équivalente (EIRP)  

<fragment>
$P_\text{EIRP} = P_S\cdot10^{\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}$
</fragment>

---

[question:AK108]

--- style="font-size: smaller;"
#### Méthode de résolution
<left>
* donné : $E = \qty{28}{\volt\per\meter}$
* donné : $P_S = \qty{300}{\watt}$
* donné : $a = \qty{0,5}{\dB}$
</left>
<right>
* donné : $g_d = \qty{0}{\dBd}$
* recherché : $d$
</right>

<fragment>
<left>
$\begin{split}P_\text{EIRP} &= P_S \cdot 10^{\frac{g_d -a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{300}{\watt} \cdot 10^{\frac{\qty{0}{\dBd} - \qty{0,5}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &\approx \qty{438,7}{\watt}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{d}\\ \Rightarrow d &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{E}\\ &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{438,7}{\watt}}}{\qty{28}{\volt\per\meter}}\\ &\approx \qty{4,10}{\meter}\end{split}$
</right>
</fragment>

---

[question:AK109]

--- style="font-size: smaller;"
#### Méthode de résolution
<left>
* donné : $E = \qty{28}{\volt\per\meter}$
* donné : $P_S = \qty{700}{\watt}$
* donné : $a = \qty{0,5}{\dB}$
</left>
<right>
* donné : $g_d = \qty{0}{\dBd}$
* recherché : $d$
</right>

<fragment>
<left>
$\begin{split}P_\text{EIRP} &= P_S \cdot 10^{\frac{g_d -a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{700}{\watt} \cdot 10^{\frac{\qty{0}{\dBd} - \qty{0,5}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &\approx \qty{1023,5}{\watt}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{d}\\ \Rightarrow d &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{E}\\ &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{1023,5}{\watt}}}{\qty{28}{\volt\per\meter}}\\ &\approx \qty{6,26}{\meter}\end{split}$
</right>
</fragment>

---

[question:AK110]

--- style="font-size: smaller;"
#### Méthode de résolution
<left>
* donné : $E = \qty{28}{\volt\per\meter}$
* donné : $P_S = \qty{75}{\watt}$
* donné : $a = \qty{1,5}{\dB}$
</left>
<right>
* donné : $g_d = \qty{11,5}{\dBd}$
* recherché : $d$
</right>

<fragment>
<left>
$\begin{split}P_\text{EIRP} &= P_S \cdot 10^{\frac{g_d -a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{75}{\watt} \cdot 10^{\frac{\qty{11,5}{\dBd} - \qty{1,5}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &\approx \qty{1230,4}{\watt}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{d}\\ \Rightarrow d &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{E}\\ &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{1230,4}{\watt}}}{\qty{28}{\volt\per\meter}}\\ &\approx \qty{6,86}{\meter}\end{split}$
</right>
</fragment>

---

[question:AK111]

--- style="font-size: smaller;"
#### Méthode de résolution
<left>
* donné : $E = \qty{28}{\volt\per\meter}$
* donné : $P_S = \qty{100}{\watt}$
* donné : $a = \qty{1,5}{\dB}$
</left>
<right>
* donné : $g_d = \qty{10,5}{\dBd}$
* recherché : $d$
</right>

<fragment>
<left>
$\begin{split}P_\text{EIRP} &= P_S \cdot 10^{\frac{g_d -a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{100}{\watt} \cdot 10^{\frac{\qty{10,5}{\dBd} - \qty{1,5}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &\approx \qty{1303,2}{\watt}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{d}\\ \Rightarrow d &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{E}\\ &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{1303,2}{\watt}}}{\qty{28}{\volt\per\meter}}\\ &\approx \qty{7,1}{\meter}\end{split}$
</right>
</fragment>

---

[question:AK112]

--- style="font-size: smaller;"
#### Méthode de résolution
<left>
* donné : $E = \qty{61}{\volt\per\meter}$
* donné : $P_S = \qty{40}{\watt}$
* donné : $a = \qty{2}{\dB}$
</left>
<right>
* donné : $g_d = \qty{18}{\dBd}$
* recherché : $d$
</right>

<fragment>
<left>
$\begin{split}P_\text{EIRP} &= P_S \cdot 10^{\frac{g_d -a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{40}{\watt} \cdot 10^{\frac{\qty{18}{\dBd} - \qty{2}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &\approx \qty{2612,5}{\watt}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}E &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{d}\\ \Rightarrow d &= \frac{\sqrt{\qty{30}{\ohm} \cdot P_\text{EIRP}}}{E}\\ &= \frac{\sqrt{\qty{30}{\ohm} \cdot \qty{2612,5}{\watt}}}{\qty{61}{\volt\per\meter}}\\ &\approx \qty{4,6}{\meter}\end{split}$
</right>
</fragment>
