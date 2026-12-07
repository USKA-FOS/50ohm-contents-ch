% ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen

* Nella calcolazione considerare solo l'energia che arriva all'antenna
* Sottrarre le perdite $a$ dovute a cavi, connettori o altri componenti
* Solo poi moltiplicare per il fattore di guadagno
* Seguono varie formule generali per ERP ed EIRP

---
### ERP

Dal corso HB3 è noto:

$P_{\mathrm{ERP}} = (P_{\mathrm{Sender}} - P_{\mathrm{Verluste}}) \cdot G_{\mathrm{Antenne}}$

<fragment>
Nella calcolazione utilizzare $\unit{\dB}$:

$P_{\mathrm{ERP}} = P_{\mathrm{Sender}} - a + g_d$
</fragment>

<fragment>
Dalla raccolta di formule con conversione da $\unit{\dB}$ a fattore di potenza:

$P_{\mathrm{ERP}} = P_{\mathrm{Sender}} \cdot 10^{\frac{g_d - a}{\qty{10}{\dB}}}$
</fragment>

---
### EIRP

Conversione da ERP a EIRP:

$P_{\mathrm{EIRP}} = P_{\mathrm{ERP}} + \qty{2,15}{\dB}$

<fragment>
Dalla raccolta di formule con conversione da $\unit{\dB}$ a fattore di potenza:

$P_{\mathrm{EIRP}} = P_{\mathrm{Sender}} \cdot 10^{\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}$
</fragment>

<fragment>
Se il guadagno è indicato in $\unit{\dBi}$:

$P_{\mathrm{EIRP}} = P_{\mathrm{Sender}} \cdot 10^{\frac{g_i - a}{\qty{10}{\dB}}}$
</fragment>

---
[question:EG501]

---
[question:EG502]

---
[question:EG503]
--- style="font-size: smaller;"
### Procedimento di soluzione

* dati: $P_{\mathrm{Sender}} = \qty{250}{\milli\watt}$
* dati: $g_i = \qty{26}{\dBi}$
* dati: $a = \qty{0}{\dB}$
* richiesto: $P_{\mathrm{EIRP}}$

<fragment>
$\begin{split} P_{\mathrm{EIRP}} &= P_{\mathrm{Sender}} \cdot 10^{\frac{g_i - a}{\qty{10}{\dB}}}\\ &= \qty{250}{\milli\watt} \cdot 10^{\frac{\qty{26}{\dBi}}{\qty{10}{\dB}}}\\ &= \qty{250}{\milli\watt} \cdot 398\\ &\approx \qty{100}{\watt} \end{split}$
</fragment>

---
[question:EG504]

<note>
* Procedimento di soluzione uguale a prima
</note>
---
[question:EG511]
--- style="font-size: smaller;"
### Procedimento di soluzione

* dati: $P_{\mathrm{EIRP}} = \qty{10}{\watt}$
* dati: $g_i = \qty{5,15}{\dBi}$
* dati: $a = \qty{0}{\dB}$
* richiesto: $P_{\mathrm{Sender}}$

<fragment>
$\begin{split} P_{\mathrm{EIRP}} &= P_{\mathrm{Sender}} \cdot 10^{\frac{g_i - a}{\qty{10}{\dB}}}\\ \Rightarrow P_{\mathrm{Sender}} &= \dfrac{P_{\mathrm{EIRP}}}{10^{\frac{g_i - a}{\qty{10}{\dB}}}}\\ &= \dfrac{\qty{10}{\watt}}{10^{\frac{\qty{5,15}{\dBi}}{\qty{10}{\dB}}}}\\ &\approx \frac{\qty{10}{\watt}}{3,27} \approx \qty{3}{\watt} \end{split}$
</fragment>

<note>
Più strade portano al risultato. Ad esempio, si può calcolare direttamente con i logaritmi.
</note>
---
[question:EG505]

<note>
Guadagno: $\qty{10}{\dB}$, quindi anche fattore $\num{10}$
</note>
---

<note>
* $\qty{10}{\dB}$ di perdita è un fattore $\num{10}$, quindi all'antenna arrivano $\qty{10}{\watt}$ ERP
* Fattore da ERP a EIRP è $\num{1,64}$
</note>
---
[question:EG506]

<note>
* Il guadagno del dipolo di $\qty{2,15}{\dBi}$ compensa esattamente le perdite del cavo
</note>
---

* Se il guadagno dell'antenna è riferito al dipolo, dobbiamo considerare ulteriormente il guadagno del dipolo quando viene richiesta l'EIRP.

---
[question:EG507]

---
[question:EG508]

---
### Procedimento di soluzione

* dati: $P_{\mathrm{Sender}} = \qty{5}{\watt}$
* dati: $g_d = \qty{5}{\dBd}$
* dati: $a = \qty{2}{\dB}$
* richiesto: $P_{\mathrm{EIRP}}$

<fragment>
$\begin{split} P_{\mathrm{EIRP}} &= P_{\mathrm{Sender}} \cdot 10^{\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{5}{\watt} \cdot 10^{\frac{\qty{5}{\dBd} - \qty{2}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{5}{\watt} \cdot 3,27\\ &\approx \qty{16,4}{\watt} \end{split}$
</fragment>

---
[question:EG509]

<note>
Procedimento di soluzione uguale a prima
</note>
---
[question:EG510]

<note>
Procedimento di soluzione uguale a prima
</note>
