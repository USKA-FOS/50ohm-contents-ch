A differenza della trasmissione vocale, molte modalità digitali (Digimodes) richiedono solo una larghezza di banda molto ridotta. Mentre i segnali vocali in SSB occupano tipicamente una larghezza di banda di circa $\qty{2,4}{\kilo\hertz}$, i Digimodes funzionano con intervalli di frequenza significativamente più stretti. Ad esempio, BPSK31 richiede solo circa $\qty{31,25}{\hertz}$ di larghezza di banda, mentre FT8 si accontenta di circa $\qty{50}{\hertz}$. I segnali generati dai Digimodes vengono solitamente modulati anch'essi in SSB sulle onde corte. La larghezza di banda HF del segnale irradiato corrisponde quindi esattamente alla larghezza di banda BF del Digimode.

[question:EE402]
[question:EE403]

All'interno della consueta larghezza di banda di ricezione SSB di circa $\qty{2,4}{\kilo\hertz}$, è possibile ricevere contemporaneamente più segnali di Digimode a banda stretta.

<margin>
[picture:718:e_digimode_ssb_empfang_mehrerer_digimodes:Diagramma a cascata della ricezione di più segnali Digimode all'interno della larghezza di banda SSB di 2,4 kHz. Ogni colonna rappresenta la trasmissione di un segnale diverso]
</margin>

[question:EE404]

Puramente dal punto di vista matematico, in una larghezza di banda SSB di $\qty{2,4}{\kilo\hertz}$ si possono inserire fino a 48 segnali FT8 ($\frac{\qty{2400}{\hertz}}{\qty{50}{\hertz}}$) o addirittura fino a 76 segnali BPSK31 ($\frac{\qty{2400}{\hertz}}{\qty{31,25}{\hertz}}$). Sul computer è quindi possibile selezionare specificamente un singolo segnale Digimode o, a seconda del software, decodificare contemporaneamente anche una moltitudine di questi segnali. Proprio questa elevata efficienza spettrale rende i Digimode a banda stretta particolarmente attraenti per l'attività radioamatoriale.

---

La Slow-Scan Television (SSTV) indica la trasmissione di immagini fisse utilizzando dati immagine digitalizzati. Le immagini vengono trasmesse riga per riga, il che consente una velocità di trasmissione relativamente bassa. Esistono diverse procedure SSTV, che differiscono tra l'altro per risoluzione, profondità colore e durata della trasmissione. Un vantaggio essenziale della SSTV è la ridotta larghezza di banda richiesta: tipicamente inferiore a $\qty{3}{\kilo\hertz}$, corrispondente quindi all'incirca alla larghezza di banda di un segnale vocale SSB. Ciò permette di utilizzare la SSTV anche nelle bande delle onde corte, rendendola particolarmente adatta per trasmissioni di immagini a livello mondiale nel radioamatoriale. La figura [ref:e_digimode_ssb_sstv] mostra un'immagine SSTV tipica.

In contrasto, c'è l'Amateur Television (ATV), in cui vengono trasmesse immagini in movimento, cioè vera televisione. A causa della quantità di informazioni significativamente maggiore, l'ATV richiede una larghezza di banda molto più ampia, tipicamente diversi megahertz, spesso $\qty{6}{\mega\hertz}$ o più. Per questo motivo, l'ATV non è realizzabile sulle bande delle onde corte e viene utilizzata solo a frequenze più elevate, solitamente a partire dalla banda dei $\qty{70}{\centi\metro}$ in su o, ad esempio, nella regione dei $\unit{\giga\hertz}$ tramite QO-100. Lì sono disponibili intervalli di frequenza sufficientemente ampi per fornire la larghezza di banda necessaria per la trasmissione di immagini in movimento.

<law>
La televisione (ATV/SSTV) è consentita solo per gli HB9-er secondo [VNV Art. 45](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_45).
</law>

[question:EE415]

<margin>
[photo:84:e_digimode_ssb_sstv:Conferma di una connessione SSTV a F1BIB da ON1GA con l'RST 575 e l'immagine originale ricevuta in aggiunta]
</margin>

<indepth>
Oggi per l'ATV viene utilizzato DVB-T.
Un'associazione radioamatoriale che si occupa intensamente di ATV, oltre a un piccolo gruppo di HB9-er intorno a HB9ATV e HB9TV, è il British Amateur Television Club [BATC](https://batc.org.uk/)
</indepth>
