Non tutte le antenne possiedono esattamente l'impedenza al loro punto di alimentazione richiesta per il collegamento a una specifica linea di alimentazione o a un trasmettitore. Se l'impedenza devia, ad esempio, dai consueti $\qty{50}{\ohm}$, deve essere adattata di conseguenza affinché la potenza RF possa essere trasmessa con la minima perdita possibile. A questo scopo, l'impedenza esistente viene *trasformata* in un'altra impedenza desiderata. Questo processo è chiamato *trasformazione di impedenza* o *adattamento di impedenza*.

Per l'adattamento o trasformazione di impedenza esistono diverse possibilità. Spesso vengono utilizzati, ad esempio:

* Trasformatori,
* linee a $\frac{\lambda}{4}$ o
* reti di adattamento composte da induttori e condensatori.

I trasformatori li abbiamo già conosciuti con l'antenna alimentata all'estremità con trasformatore 1:49. Di seguito esamineremo quindi più in dettaglio altre due possibilità: la trasformazione di impedenza con linee a $\frac{\lambda}{4}$ della sezione precedente e l'adattamento con reti LC. Diamo innanzitutto un'altra occhiata alle linee di trasformazione. A proposito, qui non importa se usiamo una linea di alimentazione simmetrica o una linea coassiale asimmetrica, la trasformazione funziona in entrambi i casi:

Con una linea la cui lunghezza elettrica è $\lambda/4$, le resistenze effettive inferiori all'impedenza caratteristica della linea vengono trasformate in resistenze maggiori dell'impedenza caratteristica della linea. Viceversa, le resistenze effettive maggiori dell'impedenza caratteristica della linea vengono trasformate in resistenze minori dell'impedenza caratteristica. Questa circostanza viene sfruttata, ad esempio, per adattare antenne ad alta impedenza a un sistema a bassa impedenza ($\qty{50}{\ohm}$).

[question:AG410]
[question:AG409]

Con una lunghezza di linea di $\lambda/2$, tuttavia, l'effetto si annulla, quindi non si verifica alcuna trasformazione di impedenza.

[question:AG412]
[question:AG416]

Per le domande seguenti ricordiamo che un dipolo a semionda è alimentato in corrente (bassa impedenza) e un dipolo a onda intera è alimentato in tensione (alta impedenza).

[question:AG413]
[question:AG414]
[question:AG415]

Se si desidera trasformare su un valore di resistenza specifico, l'impedenza caratteristica necessaria si ricava dalla media geometrica della resistenza di carico $Z_\mathrm{A}$ e della resistenza di alimentazione desiderata $Z_\mathrm{E}$ all'altra estremità del cavo:

$Z = \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}$

[question:AG417]
[question:AG418]

---

Spesso, tuttavia, vengono utilizzati anche induttori e condensatori per l'adattamento di impedenza. Spesso si trova il cosiddetto filtro Pi, che oltre al suo effetto di filtro passa-basso comporta una trasformazione di impedenza. Di conseguenza, un tale filtro Pi può essere utilizzato anche come accordatore d’antenna.

<indepth>
*Il nome «filtro Pi»* deriva dalla disposizione dei componenti nello schema elettrico, che ricorda la lettera greca $\pi$, e non ha nulla a che fare con la costante Pi $\pi$.
</indepth>

[question:AG406]