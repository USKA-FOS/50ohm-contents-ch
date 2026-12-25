--- style="font-size: 0.7em;"

## Caratteristica d'antenna e direttività

<left>
[picture:264:a_strahlungscharakteristik_dipol_richt:Caratteristica di radiazione di un'antenna direzionale rispetto a un dipolo]
* Il *rapporto anteriore/posteriore* descrive quanto meglio si trasmette e si riceve nella direzione del lobo principale rispetto alla direzione posteriore.
</left>
<right>
* Le antenne direzionali trasmettono e ricevono anche nella direzione posteriore – un effetto indesiderato.  
* Il guadagno d'antenna si riferisce solo alla direzione del lobo principale (rispetto a un dipolo o radiatore isotropo).  
</right>

---

[question:AG214]

---

[question:AG213]

--- style="font-size: 0.8em;"

## Rapporto anteriore/posteriore in decibel

<left>
[picture:263:a_strahlungscharakteristik_richt:Caratteristica di radiazione di un'antenna direzionale]
</left>
<right>
* Il rapporto anteriore/posteriore è spesso indicato in decibel.
* Potenze: $10 \log_{10}(P_V/P_R) \unit{\dB}$
* Intensità di campo: $20 \log_{10}(U_V/U_R) \unit{\dB}$
</right>

---

[question:AG217]

--- style="font-size: 0.7em;"
## Procedimento risolutivo
* dato: $P_R = \qty{0,6}{\watt}$
* dato: $P_V = \qty{15}{\watt}$
* richiesto: $\mathrm{V/R}$

<fragment>
$\begin{split}\mathrm{V/R} &= 10 \cdot \log_{10}{\left(\frac{P_V}{P_R}\right)} \unit{\dB}\\ &= 10 \cdot \log_{10}{\left(\frac{\qty{15}{\watt}}{\qty{0,6}{\watt}}\right)} \unit{\dB}\\ &\approx \qty{14}{\dB}\end{split}$
</fragment>

---

[question:AG215]

--- style="font-size: 0.7em;"
## Procedimento risolutivo
<left>
* dato: $g_D= \qty{10}{\dB}$
* dato: $\mathrm{V/R} = \qty{20}{\dB}$
</left>
<right>
* dato: $P_S = \qty{100}{\watt}$
* richiesto: $P_R$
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
## Procedimento risolutivo
<left>
* dato: $g_D= \qty{15}{\dB}$
* dato: $\mathrm{V/R} = \qty{25}{\dB}$
</left>
<right>
* dato: $P_S = \qty{6}{\watt}$
* richiesto: $P_R$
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
## Procedimento risolutivo
<left>
* dato: $U_V = \qty{300}{\micro\volt\per\meter}$
* dato: $U_R = \qty{20}{\micro\volt\per\meter}$
</left>
<right>
* dato: $U_D = \qty{128}{\micro\volt\per\meter}$
* richiesto: $g_D$, $\mathrm{V/R}$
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
