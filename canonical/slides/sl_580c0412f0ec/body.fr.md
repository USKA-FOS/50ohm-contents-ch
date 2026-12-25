<left>
[picture:978:a_swr:Onde stationnaire]
</left>
<right>
* Le rapport d’ondes stationnaires (ROS) peut souvent être indiqué directement à partir de l'impédance d'alimentation d'une antenne
* Pour une résistance purement active (sans composantes inductives ou capacitives), le ROS se calcule à partir du rapport entre la résistance de charge et l'impédance caractéristique du câble (de sorte que ROS ≥ $\num{1}$)
</right>

---

* Exemple : Une antenne de $\qty{100}{\ohm}$ sur un câble de $\qty{50}{\ohm}$ donne un ROS de $\num{2}$, tandis qu'une antenne de $\qty{10}{\ohm}$ donne un ROS de $\num{5}$
* Rappel : La résistance d'un doublet replié est d'environ $\qty{300}{\ohm}$

---
[question:AG405]
---
#### Méthode de résolution
* donné : $Z = \qty{75}{\ohm}$
* donné : $R_2 \approx \qty{300}{\ohm}$ résistance du doublet replié
* recherché : $s$

<fragment>
$s = \frac{R_2}{Z} = \frac{\qty{300}{\ohm}}{\qty{75}{\ohm}} = 4$
</fragment>
---

### Influence de l'atténuation de la ligne sur le rapport d’ondes stationnaires

* L'atténuation de la ligne réduit à la fois la puissance incidente et la puissance réfléchie
* Même si $\qty{100}{\percent}$ de l'énergie est réfléchie à l'extrémité du câble, un ROS plus bas (meilleur) peut être mesuré à l'émetteur
* Exemple : Si la moitié de la puissance est perdue à l'aller et au retour, il ne reste qu'un quart de la puissance d'origine – cela correspond à un ROS mesuré de $\num{3}$ ($\qty{25}{\percent}$ de puissance réfléchie)

---
[question:AG402]
---
[question:AG403]
---

### Effet de l'atténuation de la ligne sur le ROS mesuré

* Avec une atténuation de ligne de $\qty{5}{\dB}$ à l'aller et au retour (total $\qty{10}{\dB}$), la puissance réfléchie ne représente qu'un dixième de la puissance incidente
* Le ROS mesuré peut être calculé avec la formule :
  
<fragment>
$s = \frac{\sqrt{P_\mathrm{v}}+\sqrt{P_\mathrm{r}}}{\sqrt{P_\mathrm{v}}-\sqrt{P_\mathrm{r}}}$
</fragment>

---
[question:AG404]
---

#### Méthode de résolution
* donné : $P_V = \qty{10}{\watt}$
* donné : $a = \qty{5}{\dB}$
* recherché : $s$

<fragment>
Atténuation sur l'ensemble du câble pour l'aller et le retour : $\qty{10}{\dB}$
$P_R = P_V \cdot 10^{\frac{-10}{10}} = \dfrac{\qty{10}{\watt}}{10} = \qty{1}{\watt}$
</fragment>
<fragment>
$s = \dfrac{\sqrt{P_V}+\sqrt{P_R}}{\sqrt{P_V}-\sqrt{P_R}} = \dfrac{\sqrt{\qty{10}{\watt}}+\sqrt{\qty{1}{\watt}}}{\sqrt{\qty{10}{\watt}}-\sqrt{\qty{1}{\watt}}} = 1,92$
</fragment>