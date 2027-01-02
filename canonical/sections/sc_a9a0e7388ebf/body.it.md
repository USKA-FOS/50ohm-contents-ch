A differenza della trasmissione vocale, molte tecniche di trasmissione digitale (digimodes) richiedono solo una larghezza di banda molto ridotta. Mentre i segnali vocali in SSB occupano tipicamente una larghezza di banda di circa $\qty{2,4}{\kilo\hertz}$, i digimodes si accontentano di intervalli di frequenza significativamente più stretti. Ad esempio, BPSK31 richiede solo circa $\qty{31,25}{\hertz}$ di larghezza di banda, mentre FT8 si accontenta di circa $\qty{50}{\hertz}$. I segnali generati dai digimodes sulle onde corte sono tipicamente modulati anch'essi in SSB. La larghezza di banda RF del segnale irradiato corrisponde quindi esattamente alla larghezza di banda BF del digimode.

[question:EE402]
[question:EE403]

All'interno della consueta larghezza di banda di ricezione SSB di circa $\qty{2,4}{\kilo\hertz}$, è possibile ricevere contemporaneamente più segnali digimode a banda stretta.

<margin>
[picture:718:e_digimode_ssb_empfang_mehrerer_digimodes:Diagramma a cascata della ricezione di più segnali digimode all'interno della larghezza di banda SSB di 2,4 kHz. Ogni colonna rappresenta la trasmissione di un segnale diverso]
</margin>

[question:EE404]

Puramente dal punto di vista matematico, in una larghezza di banda SSB di $\qty{2,4}{\kilo\hertz}$ si possono inserire fino a 48 segnali FT8 ($\frac{\qty{2400}{\hertz}}{\qty{50}{\hertz}}$) o addirittura fino a 76 segnali BPSK31 ($\frac{\qty{2400}{\hertz}}{\qty{31,25}{\hertz}}$). Sul computer è poi possibile selezionare specificamente un singolo segnale digimode o, a seconda del software, decodificare contemporaneamente una moltitudine di questi segnali. Proprio questa elevata efficienza spettrale rende i digimode a banda stretta particolarmente attraenti per l'attività radioamatoriale.

---

Slow-Scan Television (SSTV) indica la trasmissione di immagini fisse utilizzando dati di immagine digitalizzati. Le immagini vengono trasmesse riga per riga, il che consente una velocità di trasmissione relativamente bassa. Esistono diverse procedure SSTV, che differiscono tra l'altro per risoluzione, profondità colore e durata di trasmissione. Un vantaggio essenziale dell'SSTV è la ridotta larghezza di banda richiesta: tipicamente inferiore a $\qty{3}{\kilo\hertz}$, corrispondente circa alla larghezza di banda di un segnale vocale SSB. Ciò permette di utilizzare l'SSTV anche nelle bande delle onde corte, rendendolo particolarmente adatto per trasmissioni di immagini a livello mondiale nel radioamatorismo. La figura [ref:e_digimode_ssb_sstv] mostra una tipica immagine SSTV.

In contrasto, c'è l'Amateur Television (ATV), in cui vengono trasmesse immagini in movimento, cioè vera televisione. A causa della quantità di informazioni significativamente maggiore, l'ATV richiede una larghezza di banda molto più ampia, tipicamente diversi megahertz, spesso $\qty{6}{\mega\hertz}$ o più. Per questo motivo, l'ATV non è realizzabile sulle bande delle onde corte e viene utilizzato solo a frequenze più elevate, di solito a partire dalla banda dei $\qty{70}{\centi\metro}$ in su o, ad esempio, nella banda dei $\unit{\giga\hertz}$ via QO-100. Lì sono disponibili intervalli di frequenza sufficientemente ampi per fornire la larghezza di banda necessaria per la trasmissione di immagini in movimento.

<law>
La televisione (ATV/SSTV) è consentita solo con licenza HB9 secondo l'[art. 45 dell'OVF](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_45).
</law>

[question:EE415]

<margin>
[photo:84:e_digimode_ssb_sstv:Conferma di un collegamento SSTV a F1BIB da ON1GA con il RST 575 e inoltre l'immagine originale ricevuta]
</margin>

<indepth>
Per l'ATV oggi si utilizza DVB-T.
Un'associazione radioamatoriale che si occupa intensamente di ATV, oltre a un piccolo gruppo di HB9 intorno a HB9ATV e HB9TV, è il British Amateur Television Club [BATC](https://batc.org.uk/)
</indepth>
