<left>
[picture:342:daempfungsglied_pi:Atténuateur en configuration PI avec source et résistance de charge]
</left>
<right>
* Affaiblit le niveau du signal de manière définie
* Évite la surmodulation ou l'endommagement des instruments de mesure
* Réduit le niveau d'entrée des amplificateurs et récepteurs à une valeur définie
</right>
<note>
Le nom configuration PI vient de la structure des résistances en forme de &Pi;
</note>

---
<left>
[picture:342:daempfungsglied_pi:Atténuateur en configuration PI avec source et résistance de charge]
</left>
<right>
* Atténuation par des résistances et conversion en chaleur
* Pour les atténuateurs symétriques, les impédances d'entrée et de sortie sont égales
* Généralement $\qty{50}{\ohm}$
</right>

---
<left>
[picture:341:daempfungsglied_t:Atténuateur en configuration T avec source et résistance de charge]
</left>
<right>
* L'atténuation est indiquée en $\unit{\dB}$
* Par ex. $\qty{20}{\dB}$ = facteur $\num{100}$
* $\qty{100}{\watt}$ de puissance d'entrée $\rightarrow\qty{1}{\watt}$ de puissance de sortie
</right>
<note>
Le nom configuration T vient de la structure des résistances en forme de T
</note>

---
[question:AD806]
--- style="font-size: smaller;"
#### Démarche de résolution
* donné : $P_1 = \qty{100}{\watt}$
* donné : $a = \qty{20}{\dB}$
* recherché : $\Delta P = P_1 - P_2$

<fragment>
$\begin{split} a &= \qty{10 \cdot \log_{10}{\left(\frac{P_1}{P_2}\right)}}{\dB}\\ \Rightarrow \frac{a}{\qty{10}{\dB}} &= \log_{10}{\left(\frac{P_1}{P_2}\right)}\\ \Rightarrow 10^{\frac{a}{\qty{10}{\dB}}} &= \frac{P_1}{P_2}\\ \Rightarrow P_2 &= \frac{P_1}{10^{\frac{a}{\qty{10}{\dB}}}}\end{split}$
</fragment>
---
<fragment>
$P_2 = \frac{P_1}{10^{\frac{a}{10}}} = \frac{\qty{100}{\watt}}{10^{\frac{20}{10}}} = \qty{1}{\watt}$
</fragment>
<fragment>
$\Delta P = P_1 - P_2 = \qty{100}{\watt} - \qty{1}{\watt} = \qty{99}{\watt}$
</fragment>
---
[question:AD803]
---
#### Démarche de résolution

* $\qty{20}{\dB}$ correspondent à une atténuation de puissance d'un facteur $\num{100}$

---
[question:AD804]
---
#### Démarche de résolution

* $\qty{6}{\dB}$ correspondent à une atténuation de puissance d'un facteur $\num{4}$

---
[question:AD805]
---
#### Démarche de résolution

* L'impédance de l'ensemble du circuit ne change pas – donc $\qty{50}{\ohm}$


---
[question:AD801]
---
[question:AD802]