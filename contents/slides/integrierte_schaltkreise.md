* *Circuito integrato (IC)*: Circuiti integrati
* Circuito complesso su un substrato semiconduttore
* Facilitano la costruzione di circuiti elettronici

---
[question:AC601]
---
## Circuito integrato a microonde monolitico (MMIC)

* Amplificatore a banda larga con pochi componenti
* Tipicamente impedenza di ingresso e di uscita di $\qty{50}{\ohm}$
* Combina componenti attivi e passivi

---
[question:AC602]
---
[question:AC603]
---
[question:AC604]
---
### Circuitazione MMIC

<left>
[picture:773:a_mmic:Circuito MMIC]
</left>
<right>
* Il punto di funzionamento è impostato tramite $R_{\textrm{BIAS}}$
* I condensatori isolano la tensione continua
* I terminali 2 e 4 sono collegati a massa
* Terminale 1: ingresso RF, terminale 3: uscita RF e alimentazione (bias)
* $U_{\textrm{CC}}$ cade attraverso $R_{\textrm{BIAS}}$ e il MMIC
</right>
<note>
</note>

---
[question:AF425]
---
#### Procedimento risolutivo
* dato: $U_{\textrm{D}} = \qty{4}{\volt}$
* dato: $U_{\textrm{CC}} = \qty{13,5}{\volt}$
* dato: $I_{\textrm{D}} = \qty{10}{\milli\ampere}$
* richiesto: $R_{\textrm{BIAS}}$

<fragment>
$R_{\textrm{BIAS}} = \frac{U_{\textrm{CC}} - U_{\textrm{D}}}{I_{\textrm{D}}} = \frac{\qty{13,5}{\volt} - \qty{4}{\volt}}{\qty{10}{\milli\ampere}} = \qty{950}{\ohm}$
</fragment>

---
[question:AF426]
---
#### Procedimento risolutivo
* dato: $U_{\textrm{D}} = \qty{4}{\volt}$
* dato: $U_{\textrm{CC}} = \qty{13,8}{\volt}$
* dato: $I_{\textrm{D}} = \qty{15}{\milli\ampere}$
* richiesto: $R_{\textrm{BIAS}}$

<fragment>
$\begin{split} R_{\textrm{BIAS}} &= \frac{U_{\textrm{CC}} - U_{\textrm{D}}}{I_{\textrm{D}}} = \frac{\qty{13,8}{\volt} - \qty{4}{\volt}}{\qty{15}{\milli\ampere}}\\ &= \qty{653,3}{\ohm} \rightarrow \qty{680}{\ohm} \end{split}$
</fragment>

---
[question:AF427]
--- style="font-size: 0.8em;"
#### Procedimento risolutivo
* dato: $U = \qty{9}{\volt}$
* dato: $R_{\textrm{BIAS}} = \qty{470}{\ohm}$
* dato: $U_{\textrm{D}} = \qty{4}{\volt}$
* richiesto: $P$
* Approccio: la corrente attraverso $R_{\textrm{BIAS}}$ è la stessa ovunque, perché non ci sono altri carichi ohmici nel circuito

<fragment>
$I_{\textrm{D}} = \frac{U_{\textrm{BIAS}}}{R_{\textrm{BIAS}}} = \frac{U-U_{\textrm{D}}}{R_{\textrm{BIAS}}} = \frac{\qty{9}{\volt}-\qty{4}{\volt}}{\qty{470}{\ohm}} = \qty{10,64}{\milli\ampere}$
</fragment>
<fragment>
$P = U_{\textrm{D}} \cdot I_{\textrm{D}} = \qty{4}{\volt} \cdot \qty{10,64}{\milli\ampere} \approx \qty{43}{\milli\watt}$
</fragment>
