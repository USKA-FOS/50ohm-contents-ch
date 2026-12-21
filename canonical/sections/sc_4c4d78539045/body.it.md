È anche possibile distribuire un flusso di dati su più portanti, che si trovano su frequenze diverse ma vicine. Tuttavia, le portanti non possono essere posizionate arbitrariamente vicine tra loro, poiché a causa delle inevitabili bande laterali, hanno una certa larghezza.

Nella tecnica di multiplazione di frequenza ortogonale (Orthogonal Frequency-Division Multiplexing, OFDM), le singole portanti vengono ora posizionate esattamente alla distanza in cui un'interferenza reciproca (la cosiddetta «diafonia») viene evitata il più possibile.

Più alta è la velocità di simbolo per portante, maggiore deve essere la distanza tra le portanti. Per questo motivo, spesso si sceglie una velocità di simbolo più piccola per ogni singola portante, in modo che possano trovare posto più portanti. La quantità di informazione trasmessa rimane qui la stessa, perché sebbene per portante possa essere trasmessa meno informazione, possono essere utilizzate più portanti affiancate. Una maggiore distanza tra le portanti è ad esempio utile per rendere il segnale più tollerante agli errori di frequenza, sia a causa di deviazioni di frequenza tra trasmettitore e ricevitore, sia a causa dell'effetto Doppler con trasmettitori o ricevitori in movimento.

Un vantaggio di questo approccio risiede nel fatto che disturbi a banda stretta disturbano solo una o poche portanti. In combinazione con procedure di correzione degli errori con trasmissione dati ridondante, che abbiamo conosciuto alcuni capitoli prima, è così possibile ottenere una trasmissione priva di errori nonostante disturbi a banda stretta.

<margin>
[picture:704:ofdm:Spettro di frequenza di un semplice segnale OFDM]
</margin>

<indepth>
La procedura OFDM viene utilizzata ad esempio anche nella radio DAB+ utilizzata in Svizzera.
</indepth>

[question:AE421]

Un ulteriore vantaggio deriva dalla minore velocità di simbolo di ogni singola portante. A causa della minore velocità di simbolo, la durata di ogni simbolo è più lunga. In caso di spostamenti temporali dovuti alla propagazione per cammini multipli, la percentuale di sovrapposizione tra i segnali (la cosiddetta interferenza intersimbolica o diafonia tra simboli) è quindi corrispondentemente minore. Può anche accadere che singole frequenze vengano cancellate o almeno fortemente attenuate a causa della propagazione per cammini multipli (si parla di fading selettivo in frequenza). Ciò può essere compensato con gli stessi meccanismi dei disturbi a banda stretta menzionati sopra. Nel caso di propagazione per cammini multipli, l'OFDM è quindi particolarmente vantaggioso.

[question:AE422]
