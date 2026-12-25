---

Molti apparecchi radio dispongono di una cosiddetta porta dati, spesso indicata come *DATA* o *$\qty{9600}{\baud}$*, come mostrato nella figura [ref:e_9600_port]. Questa porta è stata originariamente sviluppata per applicazioni Packet-Radio, oggi in gran parte sostituite da HAMNET. Ciononostante, questa connessione può essere utilizzata anche per altre modalità, ad esempio per il sistema di trasmissione vocale digitale M17. In questo caso viene collegato un modem appropriato – spesso chiamato anche TNC – come illustrato nella figura [ref:m17_tnc].

<margin>
[photo:303:e_9600_port:Apparecchio radio con porta DATA]
[photo:185:m17_tnc:Module17, un TNC per il sistema di trasmissione M17]
</margin>

La connessione $\qty{9600}{\baud}$ offre un collegamento diretto al modulatore e al demodulatore del trasmettitore-ricevitore, per elaborare i segnali con alta precisione e bassa distorsione. Per velocità dati più elevate, come quelle utilizzate dai segnali digitali ad esempio nel Packet-Radio a $\qty{9600}{\baud}$ (protocollo AX.25), è necessario bypassare l'intero percorso audio con la sua limitata risposta in frequenza e i suoi filtri (ad esempio, filtro microfonico e preamplificatore). Il percorso audio di un trasmettitore-ricevitore è normalmente sintonizzato per segnali vocali e ha una larghezza di banda limitata, spesso compresa tra $\qty{300}{\hertz}$ e $\qty{3000}{\hertz}$. Questa larghezza di banda non è sufficiente per trasmettere $\qty{9600}{\baud}$ in modo affidabile, poiché una velocità così elevata richiede una larghezza di banda maggiore. Attraverso la porta dati, i segnali vengono trasmessi senza i filtri, l'elaborazione DSP e il processo di de-enfasi presenti nel percorso audio. Ciò riduce le distorsioni e le latenze, il che è essenziale per le trasmissioni digitali per minimizzare il tasso di errore.

In sintesi: la porta $\qty{9600}{\baud}$ è specificamente progettata per elaborare dati digitali direttamente e senza le limitazioni del percorso audio, il che è necessario per una trasmissione dati ad alta velocità affidabile ed efficiente.


---

Nelle domande seguenti viene utilizzato un trasmettitore-ricevitore FM. In trasmissione, il segnale della porta DATA viene iniettato direttamente prima del modulatore FM; in ricezione, viene prelevato direttamente dopo il demodulatore FM.

[question:EF309]
[question:EF219]

<indepth>
Perché proprio $\qty{9600}{\baud}$?

$\qty{9600}{\baud}$ ($\qty{9,6}{\kilo\bit\per\second}$, se si utilizza una modulazione con un bit per simbolo) è una velocità comune per la comunicazione digitale nel radioamatoriale, in particolare nel Packet-Radio. Questo tasso di dati rappresenta un compromesso tra la velocità raggiungibile e la fattibilità tecnica nella banda di frequenza VHF/UHF, dove opera la maggior parte dei trasmettitori-ricevitori FM.
</indepth>