Una cosiddetta *linea di Lecher* è costituita da due conduttori paralleli, sui quali si formano onde a radiofrequenza stazionarie per sovrapposizione dell'onda incidente e di quella riflessa. Può essere aperta all'estremità (cfr. figura [ref:a_lecherleitung_offen]) o cortocircuitata (cfr. figura [ref:a_lecherleitung_kurzgeschlossen]). In entrambi i casi si generano distribuzioni caratteristiche di corrente e tensione, che possono essere utilizzate, ad esempio, per determinare la lunghezza d’onda.

<margin>
[picture:1112:a_lecherleitung_offen:Linea di Lecher con estremità aperta]
</margin>

In una linea di Lecher *aperta* all'estremità, all'estremità della linea non può scorrere corrente. Qui si trova quindi un minimo di corrente e contemporaneamente un massimo di tensione. Dalla legge di Ohm

$R=\frac{U}{I}$

segue che il rapporto tra tensione e corrente in questo punto diventa idealmente infinito, cioè $R=\infty$. Corrente e tensione sono spazialmente sfasate di $\frac{\lambda}{4}$ lungo la linea. A una distanza di $\frac{\lambda}{4}$ dall'estremità aperta della linea si trova quindi un massimo di corrente e contemporaneamente un minimo di tensione. Poiché lì la tensione idealmente tende a zero, secondo la legge di Ohm risulta corrispondentemente $R=0$. Dopo ogni ulteriore $\frac{\lambda}{4}$ si alternano massimo di corrente e massimo di tensione. Dopo una distanza di $\frac{\lambda}{2}$ si presenta nuovamente la stessa distribuzione di corrente e tensione, come mostrato in figura [ref:a_lecherleitung_offen].

---

In una linea di Lecher *cortocircuitata* all'estremità, i due conduttori all'estremità della linea non possono avere tensioni diverse. Qui vale quindi $U=0$. Si trova lì un minimo di tensione e contemporaneamente un massimo di corrente. Con $R=\frac{U}{I}$ segue idealmente $R=0$. A una distanza di $\frac{\lambda}{4}$ dal cortocircuito si trova invece un massimo di tensione e contemporaneamente un minimo di corrente. Poiché la corrente lì idealmente tende a zero, il rapporto $\frac{U}{I}$ diventa molto grande e idealmente vale $R=\infty$. Anche nella linea di Lecher cortocircuitata, massimi di corrente e tensione si alternano ogni $\frac{\lambda}{4}$. Dopo una distanza di $\frac{\lambda}{2}$ si presenta nuovamente la stessa distribuzione di corrente e tensione, come mostrato in figura [ref:a_lecherleitung_kurzgeschlossen].


<margin>
[picture:1111:a_lecherleitung_kurzgeschlossen:Linea di Lecher con estremità cortocircuitata]
</margin>

Quale frequenza si stabilisca come risonanza su una linea di Lecher dipende essenzialmente dalla sua lunghezza. Se cambia la lunghezza della linea, cambia quindi anche la frequenza di risonanza.

[question:AG320]

Con una lunghezza della linea di $\frac{\lambda}{2}$, la distribuzione di corrente e tensione si ripete completamente. Un'impedenza di carico all'estremità della linea appare quindi all'ingresso della linea con lo stesso valore.

Un caso speciale particolarmente importante si ottiene quando la linea di Lecher possiede, alla frequenza considerata, una lunghezza elettrica di esattamente $\frac{\lambda}{4}$. Come abbiamo visto dalle distribuzioni di corrente e tensione, su una distanza di $\frac{\lambda}{4}$ un massimo di corrente e un massimo di tensione si scambiano tra loro. In questo modo anche un'impedenza alta viene trasformata in una bassa e viceversa.

In una linea di $\frac{\lambda}{4}$ *aperta* all'estremità, l'impedenza all'estremità della linea è idealmente infinita. Dopo una distanza di $\frac{\lambda}{4}$ si trova invece all'ingresso della linea un minimo di tensione e un massimo di corrente. L'impedenza di ingresso è quindi quasi zero ($Z_\mathrm{in} \approx \qty{0}{\ohm}$). Un'estremità di linea aperta viene quindi trasformata approssimativamente in un cortocircuito da una linea lunga $\frac{\lambda}{4}$.

---

[question:AG411]

Viceversa, una linea *cortocircuitata* all'estremità possiede all'estremità della linea l'impedenza $\qty{0}{\ohm}$. Dopo una distanza di $\frac{\lambda}{4}$ all'ingresso della linea si presenta un massimo di tensione e un minimo di corrente. L'impedenza di ingresso diventa quindi molto grande ($Z_\mathrm{in} \rightarrow \infty$). Un cortocircuito all'estremità della linea viene così trasformato approssimativamente in un circuito aperto da una linea lunga $\frac{\lambda}{4}$.

<indepth>
Il comportamento di una linea di $\frac{\lambda}{4}$ può essere paragonato anche a quello di circuiti oscillanti. Una linea di $\frac{\lambda}{4}$ aperta possiede all'ingresso un'impedenza molto piccola e si comporta lì in modo simile a un *circuito oscillante serie in risonanza*. Una linea di $\frac{\lambda}{4}$ cortocircuitata possiede invece all'ingresso un'impedenza molto grande e si comporta in modo simile a un *circuito oscillante parallelo in risonanza*.
</indepth>

Nella prossima sezione [sec:impedanztransformation] esamineremo come effettuare trasformazioni di impedenza mirate con l'aiuto di linee di $\frac{\lambda}{4}$.
