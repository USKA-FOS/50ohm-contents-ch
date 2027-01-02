Nella sezione [sec:uebertragungsleitungen_2] abbiamo già conosciuto la linea di alimentazione bifilare, chiamata anche linea bifilare (cfr. figura [ref:a_huenerleiter]). Questa è costituita da due conduttori paralleli. Le linee a due fili, se alimentate e caricate in modo simmetrico, si comportano in modo simmetrico anche per quanto riguarda la distribuzione di corrente e tensione. Ciò significa che la corrente e la tensione in un punto specifico su entrambi i conduttori hanno lo stesso valore assoluto, ma segni opposti, come mostrato nella figura [ref:a_zweidrahtleitung].

<margin>
[photo:324:a_huenerleiter:Linea bifilare, detta anche linea a due fili]
</margin>

Le correnti sui due conduttori fluiscono quindi in ogni momento in direzioni opposte. Si parla di *correnti differenziali*. I campi elettromagnetici generati dai due conduttori agiscono quindi a maggiore distanza in gran parte l'uno contro l'altro e si annullano in gran parte. Una linea a due fili utilizzata in modo simmetrico irradia quindi molto poco.

<margin>
[picture:1107:a_zweidrahtleitung:Distribuzione di corrente e tensione su una linea a due fili]
</margin>

Se invece la linea di alimentazione non è completamente simmetrica, possono verificarsi *correnti in modo comune*. In questo caso, una parte della corrente scorre su entrambi i conduttori nella stessa direzione. I campi generati da queste correnti non si annullano a vicenda. La linea di alimentazione può quindi agire essa stessa come un'antenna e irradiare energia ad alta frequenza. Tali componenti di modo comune possono verificarsi, ad esempio, quando un dipolo non è costruito esattamente in modo simmetrico, quando viene collegata un'antenna o un carico asimmetrico, o quando la transizione tra un'antenna simmetrica e una linea di alimentazione asimmetrica non è disaccoppiata da un balun adeguato o da un'induttanza di modo comune.

[question:AG312]

Inoltre, specialmente nel campo vicino di altri cavi o dispositivi elettrici, può verificarsi un accoppiamento elettromagnetico più forte. Pertanto, le linee di alimentazione all'interno degli edifici sono solitamente schermate, ad esempio come cavo coassiale. In un cavo coassiale, i campi elettromagnetici della modalità differenziale si trovano in gran parte tra il conduttore interno e lo schermo. Ciò riduce sia l'irradiazione della linea di alimentazione sia l'accoppiamento di interferenze esterne.

[question:AG301]

Come cavo schermato, il cavo coassiale è una scelta adatta, che abbiamo già visto nelle sezioni [sec:uebertragungsleitungen] e [sec:uebertragungsleitungen_2]. I cavi coassiali sono disponibili in molte varianti. Nella domanda seguente vengono considerate le *proprietà ad alta frequenza* dei cavi coassiali, cioè le loro proprietà elettriche riguardanti le alte frequenze. Queste sono essenzialmente:

* l'impedenza caratteristica,
* l'attenuazione del cavo e il
* fattore di velocità,

che esamineremo più da vicino tra poco. Il raggio di curvatura, invece, è una proprietà meccanica che indica quanto strettamente il cavo può essere posato in una curva. La perdita di ritorno indica quante riflessioni sono presenti, il che dipende dal carico collegato a una linea e quindi non è una proprietà del cavo.

[question:AG303]

Il fattore di velocità deriva dal materiale dielettrico/isolante situato tra il conduttore interno e quello esterno. In esso si trova la maggior parte dell'onda elettromagnetica che viene guidata attraverso il cavo. La scelta del materiale dielettrico/isolante determina la velocità con cui un'onda può propagarsi attraverso il cavo. La velocità di propagazione nel cavo coassiale è inferiore alla velocità della luce nello spazio libero. I materiali comunemente utilizzati come materiale dielettrico/isolante sono il polietilene (PE) e il teflon (PTFE). La schiumatura crea in un certo senso una miscela con aria, in cui l'attenuazione del cavo risulta inferiore.

[question:AG314]
[question:AG302]

La velocità di propagazione ridotta dal materiale dielettrico/isolante si riflette nel fattore di velocità, che indica di quanto un cavo deve essere accorciato meccanicamente per avere una certa lunghezza elettrica (ad esempio, avere una lunghezza pari a un quarto di lunghezza d’onda). Per il fattore di velocità, nella raccolta di formule troviamo la seguente relazione:

$k_\mathrm{v} = \frac{L_\mathrm{G}}{L_\mathrm{E}} = \frac{1}{\sqrt{\epsilon_\mathrm{r}}}$

Qui $k_\mathrm{v}$ è il fattore di velocità, $L_\mathrm{G}$ la lunghezza geometrica («meccanica») e $L_\mathrm{E}$ la lunghezza elettrica. La costante dielettrica relativa $\epsilon_\mathrm{r}$ dipende dal materiale dielettrico/isolante utilizzato. Per il polietilene (PE) non espanso, possiamo ricavare dalla raccolta di formule una costante dielettrica relativa di $\num{2,29}$.

[question:AG317]
