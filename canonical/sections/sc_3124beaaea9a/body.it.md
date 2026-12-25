Il controllo automatico del guadagno *(Automatic Gain Control, abbreviato AGC)* assicura nei *ricevitori* che il *segnale di uscita* BF (*volume* di ricezione) rimanga quasi costante anche con un *segnale di ingresso* HF fluttuante al *ricevitore* (ad esempio a causa del fading) e che le fluttuazioni di *volume* siano ridotte. A tal fine, il livello di ricezione all'*uscita* del ramo del *ricevitore* viene rilevato e il *guadagno* HF viene regolato di conseguenza. In questo modo il *volume* dopo la demodulazione rimane approssimativamente uguale. L'AGC non deve essere confuso con l'ALC (Automatic Level Control), che si trova nel *ramo di trasmissione*.

<margin>
[picture:1055:e_agc:AGC in un *ricevitore supereterodina*]
</margin>

---

L'AGC può essere regolato, a seconda dell'equipaggiamento del *ricevitore*, per quanto riguarda il suo comportamento di risposta (tempo di attacco, tempo di decadimento). Le denominazioni comuni a questo proposito sono AGC Slow, AGC Normal, AGC Fast, che descrivono il comportamento di risposta temporale. L'impostazione AGC Slow o Normal è di solito utile per il funzionamento in SSB. In funzionamento in telegrafia (CW) è di solito utile l'impostazione AGC Fast o Normal, in modo che i segnali forti non possano coprire i segnali deboli e il controllo segua rapidamente. Per i metodi di *trasmissione* *digitali* può essere utile disattivare l'AGC.

[question:EF211]
[question:EF212]

<tip>
L'AGC in alcuni *ricevitori* può anche essere completamente disattivato. In tal caso è possibile un controllo manuale del *guadagno* HF, ad esempio modificando il potenziometro RF-Gain. Ciò è tuttavia utile solo per applicazioni particolari (ad esempio *sovraeccitazione* della parte di ingresso HF a causa di segnali forti), e possibilmente per metodi di *trasmissione* *digitali*.
</tip>