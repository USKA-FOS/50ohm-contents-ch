<left>
[photo:299:StepUpDownWandler: Convertitore step-down e step-up (Buck-Boost)]
</left>
<right>
* Converte tensioni continue $\rightarrow$ convertitore DC/DC
* Ad es. da $\qty{13,8}{\volt}$ a $\qty{5}{\volt}\rightarrow$ step-DOWN (convertitore abbassatore)
* Ad es. da $\qty{12}{\volt}$ a $\qty{19}{\volt}\rightarrow$ step-UP (convertitore elevatore)
</right>
<note>
Il convertitore Buck-Boost nell'immagine può essere regolato da 0,5 V a 25 V in uscita. La potenza massima è di 25 W.
</note>
---
### Rendimento

* Si generano perdite a causa dei componenti nel circuito
* Rendimento $\eta$, solitamente indicato in $\%$

<fragment>
$\eta = \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}}$
</fragment>

---
[question:AB213]
---
#### Procedimento risolutivo
* dati: $U_{\textrm{in}} = \qty{12}{\volt}$
* dati: $U_{\textrm{out}} = \qty{5}{\volt}$
* dati: $I_{\textrm{in}} = \qty{2}{\ampere}$
* dati: $I_{\textrm{out}} = \qty{3}{\ampere}$
* incognita: $\eta$

<fragment>
$\begin{split} \eta &= \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}} = \frac{U_{\mathrm{out}} \cdot I_{\mathrm{out}}}{U_{\mathrm{in}} \cdot I_{\mathrm{in}}}\\ &= \frac{\qty{5}{\volt} \cdot \qty{3}{\ampere}}{\qty{12}{\volt} \cdot \qty{2}{\ampere}} = \frac{\qty{15}{\watt}}{\qty{24}{\watt}} = \num{0,625} = \qty{62,5}{\percent} \end{split}$
</fragment>
---
[question:AB214]
---
#### Procedimento risolutivo
* dati: $U_{\mathrm{in}} = \qty{5}{\volt}$
* dati: $U_{\mathrm{out}} = \qty{12}{\volt}$
* dati: $I_{\mathrm{in}} = \qty{3}{\ampere}$
* dati: $I_{\mathrm{out}} = \qty{1}{\ampere}$
* incognita: $\eta$

<fragment>
$\begin{split} \eta &= \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}} = \frac{U_{\mathrm{out}} \cdot I_{\mathrm{out}}}{U_{\mathrm{in}} \cdot I_{\mathrm{in}}}\\ &= \frac{\qty{12}{\volt} \cdot \qty{1}{\ampere}}{\qty{5}{\volt} \cdot \qty{3}{\ampere}} = \frac{\qty{12}{\watt}}{\qty{15}{\watt}} = \num{0,8} = \qty{80}{\percent} \end{split}$
</fragment>
