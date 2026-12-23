--- style="font-size: 0.7em;"

## Antennencharakteristik und Richtwirkung

<left>
[picture:264:a_strahlungscharakteristik_dipol_richt:Strahlungscharakteristik einer Richtantenne zu einem Dipol]
* Das *Vor-/Rück-Verhältnis* beschreibt, wie viel besser in Hauptstrahlrichtung als in Rückwärtsrichtung gesendet und empfangen wird.
</left>
<right>
* Richtantennen senden und empfangen auch in Rückwärtsrichtung – ein unerwünschter Effekt.  
* Der Antennengewinn bezieht sich nur auf die Hauptstrahlrichtung (im Vergleich zu einem Dipol oder isotropen Strahler).  
</right>

---

[question:AG214]

---

[question:AG213]

--- style="font-size: 0.8em;"

## Vor-/Rück-Verhältnis in Dezibel

<left>
[picture:263:a_strahlungscharakteristik_richt:Strahlungscharakteristik einer Richtantenne]
</left>
<right>
* Das Vor-/Rück-Verhältnis wird häufig in Dezibel angegeben.
* Leistungen: $10 \log_{10}(P_V/P_R) \unit{\dB}$
* Feldstärken: $20 \log_{10}(U_V/U_R) \unit{\dB}$
</right>

---

[question:AG217]

--- style="font-size: 0.7em;"
## Lösungsweg
* gegeben: $P_R = \qty{0,6}{\watt}$
* gegeben: $P_V = \qty{15}{\watt}$
* gesucht: $\mathrm{V/R}$

<fragment>
$\begin{split}\mathrm{V/R} &= 10 \cdot \log_{10}{\left(\frac{P_V}{P_R}\right)} \unit{\dB}\\ &= 10 \cdot \log_{10}{\left(\frac{\qty{15}{\watt}}{\qty{0,6}{\watt}}\right)} \unit{\dB}\\ &\approx \qty{14}{\dB}\end{split}$
</fragment>

---

[question:AG215]

--- style="font-size: 0.7em;"
## Lösungsweg
<left>
* gegeben: $g_D= \qty{10}{\dB}$
* gegeben: $\mathrm{V/R} = \qty{20}{\dB}$
</left>
<right>
* gegeben: $P_S = \qty{100}{\watt}$
* gesucht: $P_R$
</right>

<left>
<fragment>
$\begin{split}P_V &= P_{ERP}\\ &= P_S \cdot 10^{\frac{g_D}{\qty{10}{\dB}}}\\ &= \qty{100}{\watt} \cdot 10^{\frac{\qty{10}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{1000}{\watt}\end{split}$
</fragment>
</left>
<right>
<fragment>
$\begin{split}\qty{20}{\dB} &= 10 \cdot \log_{10}{\left(\frac{P_V}{P_R}\right)} \unit{\dB}\\ \Rightarrow \frac{P_V}{P_R} &= 10^{\frac{\qty{20}{\dB}}{\qty{10}{\dB}}}\\ &= 100\\ \Rightarrow P_R &= \frac{P_V}{100}\\ &= \frac{\qty{1000}{\watt}}{100}\\ &= \qty{10}{\watt}\end{split}$
</fragment>
</right>
---

[question:AG216]

--- style="font-size: 0.7em;"
## Lösungsweg
<left>
* gegeben: $g_D= \qty{15}{\dB}$
* gegeben: $\mathrm{V/R} = \qty{25}{\dB}$
</left>
<right>
* gegeben: $P_S = \qty{6}{\watt}$
* gesucht: $P_R$
</right>

<left>
<fragment>
$\begin{split}P_V &= P_{ERP}\\ &= P_S \cdot 10^{\frac{g_D}{\qty{10}{\dB}}}\\ &= \qty{6}{\watt} \cdot 10^{\frac{\qty{15}{\dB}}{\qty{10}{\dB}}}\\ &\approx \qty{189,7}{\watt}\end{split}$
</fragment>
</left>
<right>
<fragment>
$\begin{split}\qty{25}{\dB} &= 10 \cdot \log_{10}{\left(\frac{P_V}{P_R}\right)} \unit{\dB}\\ \Rightarrow \frac{P_V}{P_R} &= 10^{\frac{\qty{25}{\dB}}{\qty{10}{\dB}}}\\ &\approx 316,2\\ \Rightarrow P_R &= \frac{P_V}{316,2}\\ &= \frac{\qty{189,7}{\watt}}{316,2}\\ &\approx \qty{0,6}{\watt}\end{split}$
</fragment>
</right>

---

[question:AG218]

--- style="font-size: smaller;"
## Lösungsweg
<left>
* gegeben: $U_V = \qty{300}{\micro\volt\per\meter}$
* gegeben: $U_R = \qty{20}{\micro\volt\per\meter}$
</left>
<right>
* gegeben: $U_D = \qty{128}{\micro\volt\per\meter}$
* gesucht: $g_D$, $\mathrm{V/R}$
</right>

<left>
<fragment>
$\begin{split}g_D &= 20 \cdot \log_{10}{\left(\frac{U_V}{U_D}\right)} \unit{\dB}\\ &= 20 \cdot \log_{10}{\left(\frac{\qty{300}{\micro\volt\per\meter}}{\qty{128}{\micro\volt\per\meter}}\right)}\\ &\approx \qty{7,4}{\dB}\end{split}$
</fragment>
</left>
<right>
<fragment>
$\begin{split}\mathrm{V/R} &= 20 \cdot \log_{10}{\left(\frac{U_V}{U_R}\right)} \unit{\dB}\\ &= 20 \cdot \log_{10}{\left(\frac{\qty{300}{\micro\volt\per\meter}}{\qty{20}{\micro\volt\per\meter}}\right)}\\ &\approx \qty{23,5}{\dB}\end{split}$
</fragment>
</right>
