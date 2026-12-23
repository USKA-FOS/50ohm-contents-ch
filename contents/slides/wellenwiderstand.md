--- style="font-size: 0.8em;"
## Zweidrahtleitung

* Der Wellenwiderstand $Z_0$ hängt vom Verhältnis des doppelten Mittenabstands der Leiter ($a$) zum Leiterdurchmesser ($d$) sowie vom Dielektrikum ab
* Formel aus der Formelsammlung mit $\epsilon_\mathrm{r}$ als relative Dielektrizitätszahl:

<fragment>
$Z_0 = \dfrac{\qty{120}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{2 \cdot a}{d}\right)}$
</fragment>

---
[question:AG305]
--- style="font-size: 0.8em;"
## Lösungsweg
* gegeben: $d = \qty{2}{\milli\meter}$, $a = \qty{20}{\centi\meter}$, $\epsilon_\mathrm{r} \approx 1$ (Luft)
* gesucht: $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{120}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{2 \cdot a}{d}\right)}\\ &= \dfrac{\qty{120}{\ohm}}{\sqrt{1}} \cdot \ln{\left(\dfrac{2 \cdot \qty{200}{\milli\meter}}{\qty{2}{\milli\meter}}\right)}\\ &\approx \qty{635}{\ohm}\end{split}$
</fragment>
--- style="font-size: 0.8em;"
## Koaxialleitung

* Der Wellenwiderstand $Z_0$ hängt vom Verhältnis des Innendurchmessers des Außenleiters ($D$) zum Durchmesser des Innenleiters ($d$) sowie vom Dielektrikum ab
* Formel aus der Formelsammlung mit $\epsilon_\mathrm{r}$ als relative Dielektrizitätszahl:

<fragment>
$Z_0 = \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}$
</fragment>

---
[question:AG306]
--- style="font-size: 0.8em;"
## Lösungsweg
* gegeben: $D = \qty{5}{\milli\meter}$, $d = \qty{1}{\milli\meter}$, $\epsilon_\mathrm{r} \approx 1$ (Luft)
* gesucht: $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}\\ &= \dfrac{\qty{60}{\ohm}}{\sqrt{1}} \cdot \ln{\left(\dfrac{\qty{5}{\milli\meter}}{\qty{1}{\milli\meter}}\right)}\\ &\approx \qty{97}{\ohm}\end{split}$
</fragment>
---
[question:AG307]
--- style="font-size: 0.8em;"
## Lösungsweg
* gegeben: $d = \qty{0,7}{\milli\meter}$, $D = \qty{4,4}{\milli\meter}$, $\epsilon_\mathrm{r} = 2,29$ (PE)
* gesucht: $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}\\ &= \dfrac{\qty{60}{\ohm}}{\sqrt{2,29}} \cdot \ln{\left(\dfrac{\qty{4,4}{\milli\meter}}{\qty{0,7}{\milli\meter}}\right)}\\ &\approx \qty{72,9}{\ohm} \approx \qty{75}{\ohm}\end{split}$
</fragment>
---
## Anpassung

* Wird ein Bauteil oder eine Antenne angeschlossen, die exakt den Wellenwiderstand der Leitung aufweist, spricht man von Anpassung
* Bei Anpassung werden Wellen am Abschluss nicht reflektiert

---
[question:AG304]