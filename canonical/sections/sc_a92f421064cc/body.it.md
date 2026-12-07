Un'altra possibilità per la soppressione delle correnti sulla calza consiste nell'utilizzare una linea di deviazione di $\lambda / 2$.

[question:AG420]

<margin>
[picture:562:e_umwegleitung:Linea di deviazione]
</margin>

Come funziona una tale linea di deviazione verrà spiegato di seguito.

Un'antenna simmetrica necessita in entrambi i punti di connessione di una tensione RF rispetto alla terra. Qui le tensioni devono essere di uguale grandezza in valore assoluto, ma con segno opposto, cioè sfasate di $\qty{180}{\degree}$.

Uno sfasamento del genere può essere ottenuto tramite una linea di deviazione di $\lambda / 2$. Ad esempio, si possono collegare *entrambi* i punti di connessione di un dipolo ripiegato al conduttore interno, dove un punto di connessione viene collegato dietro una linea di deviazione che produce uno sfasamento di $\qty{180}{\degree}$.

La calza del cavo coassiale avrà allora potenziale di terra e non si generano correnti sulla calza.

Bisogna però fare attenzione alle impedenze. Sebbene la linea di deviazione non trasformi direttamente l'impedenza, il collegamento di un'antenna in questo modo comporta comunque una trasformazione dell'impedenza. L'antenna deve presentare un'impedenza quattro volte superiore a quella del cavo coassiale affinché ci sia adattamento. La causa di ciò è che ogni punto di connessione dell'antenna rispetto alla terra presenta solo metà della resistenza, ma entrambi i punti di connessione vengono collegati in parallelo, cioè entrambi al conduttore interno.

---

<tip>
Per le due seguenti domande sulla linea di deviazione è sufficiente *ricordare* che l'antenna rappresentata è un dipolo ripiegato e che una linea di deviazione di $\lambda/2$ produce uno sfasamento di $\qty{180}{\degree}$.
</tip>

[question:AG423]

<indepth>
Il *collegamento della calza del coassiale* al punto centrale del dipolo ripiegato è opzionale e ha spesso ragioni meccaniche (ad esempio, in questo modo il dipolo ripiegato può essere collegato conduttivamente a un supporto metallico messo a terra).
</indepth>

---

[question:AG424]

<attention>
Sebbene il circuito complessivo risulti in una trasformazione di impedenza 1:4, nella linea di deviazione stessa non viene effettuata alcuna trasformazione di impedenza.
</attention>
