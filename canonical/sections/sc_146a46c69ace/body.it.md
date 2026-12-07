Una «balaise radio» (in inglese: beacon) è un impianto trasmittente radioamatoriale che funziona automaticamente, emettendo segnali definiti in modo continuo o a intervalli regolari. Serve in particolare per osservare le condizioni di propagazione, per valutare la ricevibilità e per misurazioni tecniche. Esistono anche balise radio a bordo di satelliti radioamatoriali. Nei satelliti radioamatoriali, le balise hanno spesso anche un'importante funzione di identificazione e monitoraggio del [sec:satelliten] e per la trasmissione di telemetria.

Le balise radio trasmettono generalmente su una frequenza prestabilita e possono essere gestite in posizioni fisse o su piattaforme mobili, ad esempio satelliti. Poiché la loro ricevibilità dipende fortemente dalle mutevoli condizioni di propagazione della rispettiva banda radio, una balise può servire come indicatore delle attuali condizioni di propagazione sul percorso di propagazione tra la balise e il luogo di ricezione.

Se ad esempio si riesce a ricevere bene una balise dal Sud America sulle onde corte, questo è un'indicazione che le condizioni di propagazione per le comunicazioni radio in quella direzione potrebbero essere favorevoli.

Le balise Aurora nella banda VHF possono fornire indicazioni sul fatto che sia attualmente presente una propagazione Aurora e quindi che siano possibili connessioni DX in direzione della Scandinavia. Con balise note sulle bande VHF, UHF e SHF si può ad esempio verificare l'impianto ricevente e stabilire se un'antenna direzionale è correttamente orientata. Le balise servono anche per verificare la sensibilità del ricevitore, il livello del segnale e la precisione della frequenza.

<indepth>
Ulteriori possibilità per osservare le condizioni di propagazione

Oltre alle balise radio, oggi esistono altri sistemi con cui è possibile osservare le attuali condizioni di propagazione. Tra questi ad esempio

- [PSK Reporter](https://pskreporter.info/pskmap.html) e la

- [Reverse Beacon Network](https://www.reversebeacon.net/).

Questi sistemi non sono balise radio. Raccolgono automaticamente rapporti di ricezione o informazioni sulle emissioni rilevate di stazioni radioamatoriali e le rappresentano quasi in tempo reale su una mappa.

Anche [WSPR](https://www.wsprnet.org/) viene spesso utilizzato per studiare le condizioni di propagazione. In questo caso vengono emessi segnali molto deboli e standardizzati, che vengono ricevuti e valutati da numerose stazioni riceventi gestite automaticamente.

Una descrizione dettagliata di questi sistemi supererebbe l'ambito di questo capitolo. Tuttavia, nell'attività radio pratica sono utili integrazioni per osservare le attuali condizioni di propagazione.
</indepth>

<tip>
Dove si trovano le *balise VHF, UHF e SHF*?

Per la Svizzera, l'USKA offre una [panoramica delle frequenze delle balise](https://uska.ch/de/download/baken-schweiz-liechtenstein-hb9mdp-stand-16-11-2025/).
</tip>

[question:BE409]

---

Il progetto internazionale delle balise [IBP](https://www.ncdxf.org/beacon/) consiste in un numero maggiore di balise distribuite in diversi paesi su tutti i continenti. Le singole balise trasmettono in una sequenza temporale prestabilita sulle cinque frequenze IBP, utilizzando ciascuna frequenza per circa 10 secondi. In questo modo si può valutare rapidamente quanto siano buone le attuali condizioni di propagazione sulla rispettiva banda.

Nei piani di banda IARU sono previste bande di frequenza speciali per le balise. Queste bande di frequenza per balise non dovrebbero essere utilizzate per il normale traffico radio. Nella tabella [ref:n_baken_frequenzbereiche] sono elencate le bande per balise previste nel piano di banda IARU Regione 1 per le bande delle onde corte.

<margin>
*Bande di frequenza per balise delle onde corte*

| l: Banda | X: Banda di frequenza | Frequenza IBP  |
| $\qty{10}{\meter}$ | $\qtyrange{28190}{28225}{\kilo\hertz}$ | $\qty{28.200}{\mega\hertz}$ |
| $\qty{12}{\meter}$ | $\qtyrange{24929}{24931}{\kilo\hertz}$ | $\qty{24.930}{\mega\hertz}$ |
| $\qty{15}{\meter}$ | $\qtyrange{21149}{21151}{\kilo\hertz}$ | $\qty{21.150}{\mega\hertz}$ |
| $\qty{17}{\meter}$ | $\qtyrange{18109}{18111}{\kilo\hertz}$ | $\qty{18.110}{\mega\hertz}$ |
| $\qty{20}{\meter}$ | $\qtyrange{14099}{14101}{\kilo\hertz}$ | $\qty{14.100}{\mega\hertz}$ |
[table:n_baken_frequenzbereiche:Bande di frequenza per balise secondo il piano di banda IARU e frequenze IBP]
</margin>

% [question:BE410]
% [question:VD119]

% Modifiche nella revisione
% Correzione di errori e precisazioni
% Approfondimento Reverse Beacon Network, pskreporter e WSPR
