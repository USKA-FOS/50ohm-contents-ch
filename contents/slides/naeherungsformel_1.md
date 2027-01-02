## Formula approssimata per l’intensità di campo
<left>
* Calcolo dell’intensità di campo elettrico
* A una distanza da un radiatore
* Con potenza e guadagno dati
* Vale solo per $d > \frac{\lambda}{2\pi}$ <br/> (al di fuori del campo vicino reattivo)
</left>
<right>
$\begin{split} E &= \dfrac{\sqrt{\qty{30}{\ohm} \cdot P_A \cdot G_i}}{d}\\ &= \dfrac{\sqrt{\qty{30}{\ohm} \cdot P_{\textrm{EIRP}}}}{d} \end{split}$
</right>

---
## Formula approssimata per la distanza
<left>
* Con intensità di campo data
* Riorganizzare rispetto a $d$
</left>
<right>
$\begin{split} d &= \dfrac{\sqrt{\qty{30}{\ohm} \cdot P_A \cdot G_i}}{E}\\ &= \dfrac{\sqrt{\qty{30}{\ohm} \cdot P_{\textrm{EIRP}}}}{E} \end{split}$
</right>

---
[question:EK108]
---
### Procedimento di soluzione
<left>
* dato: $E = \qty{28}{\volt\per\meter}$
* dato: $g_d = \qty{7,5}{\dBd}$
* dato: $P_S = \qty{100}{\watt}$
</left>
<right>
* dato: $a_{\textrm{Kabel}} = \qty{1,5}{\dB}$
* richiesto: $P_{\textrm{EIRP}}$
* richiesto: $d$
</right>

<left>
<fragment>
$\begin{split} P_{\textrm{EIRP}} &= P_S \cdot 10^{\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &= \qty{100}{\watt} \cdot 10^{\frac{\qty{7,5}{\dBd} - \qty{1,5}{\dB} + \qty{2,15}{\dB}}{\qty{10}{\dB}}}\\ &\approx \qty{100}{\watt} \cdot 6,5\\ &= \qty{650}{\watt} \end{split}$
</fragment>
</left>
<right>
<fragment>
$\begin{split} d &= \dfrac{\sqrt{\qty{30}{\ohm} \cdot P_{\textrm{EIRP}}}}{E}\\ &= \dfrac{\sqrt{\qty{30}{\ohm} \cdot \qty{650}{\watt}}}{\qty{28}{\volt\per\meter}}\\ &\approx \qty{5}{\meter} \end{split}$
</fragment>
</right>

---
### Domanda bonus

I $\qty{5}{\meter}$ calcolati non si trovano nel campo vicino reattivo per la banda dei $\qty{10}{\meter}$ della domanda?

<fragment>
$\begin{split} d &> \frac{\lambda}{2\pi}\\ \qty{5}{\meter} &> \frac{\qty{10}{\meter}}{2\pi}\\ \qty{5}{\meter} &> \qty{1,6}{\meter} \end{split}$
</fragment>

---
[question:EK106]
---
### Soluzione

* La distanza di sicurezza per la protezione delle persone vale solo per $d > \frac{\lambda}{2\pi}$ (al di fuori del campo vicino reattivo)
* Banda dei $\qty{160}{\meter}$: $\qty{25,5}{\meter}$
* Banda degli $\qty{80}{\meter}$: $\qty{12,7}{\meter}$

---
[question:EK105]

<note>
Si trova nel campo vicino reattivo, come abbiamo calcolato prima
</note>
