<left>
[picture:342:daempfungsglied_pi:Attenuatore in configurazione PI con sorgente e resistenza di carico]
</left>
<right>
* Attenua il livello del segnale in modo definito
* Evita la sovraeccitazione o il danneggiamento degli strumenti di misura
* Riduce il livello d'ingresso per amplificatori e ricevitori a un livello definito
</right>
<note>
Il nome configurazione PI deriva dalla struttura delle resistenze a forma di &Pi;
</note>

---
<left>
[picture:342:daempfungsglied_pi:Attenuatore in configurazione PI con sorgente e resistenza di carico]
</left>
<right>
* Attenuazione tramite resistenze e conversione in calore
* Negli attenuatori simmetrici, le impedenze d'ingresso e d'uscita sono uguali
* Solitamente $\qty{50}{\ohm}$
</right>

---
<left>
[picture:341:daempfungsglied_t:Attenuatore in configurazione T con sorgente e resistenza di carico]
</left>
<right>
* L'attenuazione è indicata in $\unit{\dB}$
* ad es. $\qty{20}{\dB}$ = fattore $\num{100}$
* $\qty{100}{\watt}$ potenza d’ingresso $\rightarrow\qty{1}{\watt}$ potenza d’uscita
</right>
<note>
Il nome configurazione T deriva dalla struttura delle resistenze a forma di T
</note>

---
[question:AD806]
--- style="font-size: smaller;"
#### Procedimento risolutivo
* dato: $P_1 = \qty{100}{\watt}$
* dato: $a = \qty{20}{\dB}$
* richiesto: $\Delta P = P_1 - P_2$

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
#### Procedimento risolutivo

* $\qty{20}{\dB}$ corrispondono a un'attenuazione di potenza con un fattore $\num{100}$

---
[question:AD804]
---
#### Procedimento risolutivo

* $\qty{6}{\dB}$ corrispondono a un'attenuazione di potenza con un fattore $\num{4}$

---
[question:AD805]
---
#### Procedimento risolutivo

* L'impedenza per il circuito complessivo non cambia – quindi $\qty{50}{\ohm}$


---
[question:AD801]
---
[question:AD802]