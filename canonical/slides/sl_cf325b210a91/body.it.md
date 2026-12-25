--- style="font-size: 0.8em;"
## Trasformazione d'impedenza nel cavo di alimentazione

* Un'impedenza caratteristica diversa dalla resistenza di carico provoca, oltre alle onde stazionarie, una trasformazione d'impedenza
* La sorgente del segnale «vede» resistenze diverse alle estremità del cavo
* Le linee di $\lambda/4$ trasformano piccole resistenze attive in grandi e grandi in piccole
* Le linee di $\lambda/2$ non causano trasformazione d'impedenza

---
[question:AG410]

---
[question:AG409]

---
[question:AG412]

---
[question:AG416]
---

## Alimentazione di dipoli a semionda e a onda intera

<left>
[picture:312:a_impedanztransformation_speiseleitung:Dipolo a semionda con trasformazione d'impedenza tramite linea di alimentazione]
</left>
<right>
* Dipolo a semionda: alimentato in corrente (bassa impedenza)
* Dipolo a onda intera: alimentato in tensione (alta impedenza)
</right>

---
[question:AG413]

---
[question:AG414]

---
[question:AG415]
---

## Calcolo dell'impedenza caratteristica
* Per una trasformazione d'impedenza mirata vale: $Z = \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}$
* L'impedenza caratteristica risulta come media geometrica tra l'impedenza di alimentazione e quella di carico

---
[question:AG417]
---
## Procedimento risolutivo
* dati: $Z_\mathrm{A} = \qty{60}{\ohm}$
* dati: $Z_\mathrm{E} = \qty{240}{\ohm}$
* incognita: $Z$

<fragment>
$\begin{split}Z &= \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}\\ &= \sqrt{\qty{240}{\ohm} \cdot \qty{60}{\ohm}}\\ &= \qty{120}{\ohm}\end{split}$ 
</fragment>
---
[question:AG418]
---
## Procedimento risolutivo
* dati: $Z_\mathrm{A} = \qty{240}{\ohm}$
* dati: $Z_\mathrm{E} = \qty{600}{\ohm}$
* incognita: $Z$

<fragment>
$\begin{split}Z &= \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}\\ &= \sqrt{\qty{600}{\ohm} \cdot \qty{240}{\ohm}}\\ &\approx \qty{380}{\ohm}\end{split}$ 
</fragment>
--- style="font-size: 0.8em;"

## Adattamento d'impedenza con filtri Pi

<left>
[picture:425:a_impedanztransformation_pi_filter:Filtro Pi per la trasformazione d'impedenza]
</left>
<right>
* Induttori e condensatori sono utilizzati per l'adattamento d'impedenza
* I filtri Pi agiscono come filtri passa-basso e trasformano l'impedenza
* Possono essere usati come accordatori d’antenna
</right>

<note>
Il nome «filtro Pi» deriva dalla disposizione dei componenti, che ricorda la lettera greca $\pi$. Il nome non ha nulla a che fare con la costante Pi.
</note>

---
[question:AG406]
