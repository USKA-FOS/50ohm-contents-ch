## Erregerantenne (Feed)

<left>
[picture:850:a_parabolspiegel_schnitt:Schnitt durch einen Parabolspiegel mit Antenne]
</left>
<right>
* Im Brennpunkt vor dem Parabolspiegel wird die Erregerantenne platziert
* Geeignet: Dipole, Helixantennen (zirkulare Polarisation) und Hornstrahler
</right>

---
## Helixantenne

<left>
[picture:10107:a_helixantenne_folie:Helixantenne]
</left>
<right>
* Drahtwendel vor einer Reflektorscheibe
* Erzeugt zirkulare Polarisation
</right>
<note>
* Der Wickelsinn der Wendel bestimmt die Drehrichtung, die Reflektorscheibe kehrt sie nicht um
* Der Parabolspiegel kehrt die Drehrichtung um: Für rechtszirkulare Abstrahlung (z. B. Uplink zu QO-100) braucht es eine linksgängige Wendel
</note>

---
## Hornstrahler und Hohlleiter

<left>
[picture:1105:a_hornstrahler_folie:Hornstrahler]
</left>
<right>
* Hornstrahler können mit einem Hohlleiter gespeist werden
* In Hohlleitern, also Metallrohren, wird die Mikrowellenenergie durch Reflexion an den Außenwänden geführt
</right>

---
## Hohlleiter im Detail

* Hohlleiter leiten Mikrowellen, indem sie diese an ihren metallischen Außenwänden reflektieren
* Über ein Horn wird die Welle abgestrahlt; empfangene Wellen gelangen umgekehrt über das Horn in den Hohlleiter

---
[question:AG225]
--- style="font-size: 0.8em;"
## Gewinn eines Parabolspiegels

$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot d}{\lambda}\right)^2 \cdot \eta\right)}\unit{\dBi}$

* Berechnung mit der Formel in der Formelsammlung
* Abhängig vom Verhältnis Durchmesser zu Wellenlänge und vom Wirkungsgrad $\eta$
* Üblicherweise sehr hoher Gewinn

---
[question:AG226]
--- style="font-size: 0.8em;"
## Lösungsweg

* gegeben: $d = \qty{30}{\centi\meter}$, $f = \qty{5,7}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$; gesucht: $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{5,7}{\giga\hertz}} \approx \qty{0,053}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,3}{\meter}}{\qty{0,053}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{25,1}{\dBi}$
</fragment>
---
[question:AG227]
--- style="font-size: 0.8em;"
## Lösungsweg

* gegeben: $d = \qty{80}{\centi\meter}$, $f = \qty{5,7}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$; gesucht: $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{5,7}{\giga\hertz}} \approx \qty{0,053}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,8}{\meter}}{\qty{0,053}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{33,6}{\dBi}$
</fragment>
---
[question:AG228]
--- style="font-size: 0.8em;"
## Lösungsweg

* gegeben: $d = \qty{80}{\centi\meter}$, $f = \qty{10,4}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$; gesucht: $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{10,4}{\giga\hertz}} \approx \qty{0,029}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,8}{\meter}}{\qty{0,029}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{38,8}{\dBi}$
</fragment>
---
[question:AG229]
--- style="font-size: 0.8em;"
## Lösungsweg

* gegeben: $d = \qty{120}{\centi\meter}$, $f = \qty{10,4}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$; gesucht: $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{10,4}{\giga\hertz}} \approx \qty{0,029}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{1,2}{\meter}}{\qty{0,029}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{42,3}{\dBi}$
</fragment>