Lo spettro delle onde elettromagnetiche rappresenta una risorsa preziosa e non riproducibile. Per una convivenza ordinata, pertanto, a livello internazionale e nazionale, intervalli di frequenza sono assegnati a diversi utenti.

<law>
- L'[ordinanza sull'utilizzazione dello spettro delle radiofrequenze (OUS)](https://www.fedlex.admin.ch/eli/cc/2020/1024/de) contiene prescrizioni vincolanti per il radioamatoriale.

- Le autorizzazioni basate su certificati di capacità sono stabilite in
[OUS art. 44–46](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_44).

- Gli intervalli di frequenza ammessi per HB3 e HB9 sono stabiliti in
[OUUS art. 6 e allegato 4](https://www.fedlex.admin.ch/eli/cc/2020/914/de#annex_4).
Si noti che nelle note a piè di pagina sono indicate ulteriori restrizioni.
</law>

I requisiti per partecipare al servizio di radioamatore sono descritti nell'[articolo 44 dell'OUUS](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_44). Qui si distingue tra il *certificato di capacità di radioamatore* (HB9, CEPT) e la *licenza per principianti per radioamatori e radioamatrici* (HB3, Novice). L'[articolo 45 dell'OUUS](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_45) stabilisce quali modalità operative sono consentite con quale certificato di capacità, e l'[articolo 46 dell'OUUS](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_46) determina che l'UFCOM stabilisce quali intervalli di frequenza e come siano messi a disposizione del radioamatoriale.

Gli intervalli di frequenza ammessi per il radioamatoriale sono poi stabiliti nell'[allegato 4 dell'OUUS](https://www.fedlex.admin.ch/eli/cc/2020/914/de#annex_4) dell'[ordinanza dell’UFCOM sull’utilizzazione dello spettro delle radiofrequenze (OUUS)](https://www.fedlex.admin.ch/eli/cc/2020/914/de), separatamente per la licenza HB9 e quella HB3 (vedi [sec:frequenzzuteilung]).

Le emissioni possono occupare solo la larghezza di banda necessaria per una trasmissione corretta. Questo principio deriva dal Regolamento delle radiocomunicazioni (RR) dell'ITU, su cui si basa anche il piano nazionale di assegnazione delle frequenze (NaFZ) (art. 3 OUS).

In questo contesto, occorre prestare attenzione ai seguenti punti:

* La modalità operativa scelta determina la larghezza di banda occupata: la CW richiede meno della SSB, la SSB meno della AM o FM.
* L'intera emissione deve trovarsi all'interno degli intervalli di frequenza assegnati, quindi anche in prossimità dei limiti di banda.
* Si dovrebbero rispettare le raccomandazioni del piano di banda IARU (vedi [sec:iaru_bandplan]) riguardo alle modalità operative e alle larghezze di banda. Le figure [ref:n_bandplan_80m] e [ref:n_bandplan_20m] mostrano la suddivisione delle modalità operative all'interno di una banda radioamatoriale, a titolo esemplificativo per la banda degli 80 m e quella dei 20 m (solo HB9).
* Emissioni indesiderate come emissioni spurie e armoniche devono essere evitate (vedi [sec:unerwuenschte_aussendungen_1]).

<indepth>
La larghezza di banda necessaria per un dato tipo di modulazione è l'ampiezza della banda di frequenza che è appena sufficiente per garantire la trasmissione di informazioni con la velocità e la qualità richieste in condizioni stabilite.

**Formule di calcolo per tipo di modulazione (ITU-R SM.1138)**
La larghezza di banda necessaria ($B_n$) viene calcolata in base al tipo di modulazione con formule specifiche. Ecco i principali esempi standard:

* *Modulazione di ampiezza (AM – doppia banda laterale, ad es. radio su onde medie e corte):*
  La formula è $B_n = 2 \cdot M$. Qui $M$ rappresenta la massima frequenza di modulazione in hertz (con una massima frequenza audio di 4,5 kHz, $B_n$ è quindi 9 kHz).
  
* *Modulazione a banda laterale unica (SSB, ad es. radioamatoriale):*
  La formula è $B_n = M$. Viene trasmessa solo una banda laterale senza portante, dimezzando così la larghezza di banda (con una frequenza audio di 3 kHz, $B_n$ è esattamente 3 kHz).
  
* *Modulazione di frequenza (FM, ad es. radio FM o radiotelefonia):*
  La formula è $B_n = 2 \cdot M + 2 \cdot D \cdot K$. Qui $M$ è la massima frequenza di modulazione, $D$ la massima deviazione di frequenza portante e $K$ un fattore di correzione (solitamente $K = 1$).
  
* *Telegrafia Morse (CW – portante interrotta senza modulazione):*
  La formula è $B_n = B \cdot K$. Qui $B$ è la velocità telegrafica in baud e $K$ un fattore per la sagomatura del segnale (tipicamente $K = 3$ a $5$).

Mentre la **larghezza di banda necessaria** è un valore teorico di pianificazione, la **larghezza di banda occupata** descrive la distribuzione di potenza effettiva e misurabile di un trasmettitore reale nello spettro di frequenza.
</indepth>


<tip>
All'interno delle bande di frequenza assegnate, è consuetudine disporre le modalità operative in base alla larghezza di banda occupata.
Questa non è una prescrizione ufficiale, ma una raccomandazione del piano di banda IARU (vedi [sec:iaru_bandplan]). Tuttavia, chi ignora questa consuetudine diventa estremamente impopolare sulle bande. La figura [ref:n_bandplan_80m] mostra l'esempio della banda degli 80 m, la figura [ref:n_bandplan_20m] quella della banda dei 20 m.
</tip>

Come abbiamo imparato, la larghezza di banda di trasmissione occupata dipende dal tipo di modulazione e, nel caso della FM, anche dalla deviazione. A differenza di alcuni altri paesi, la Svizzera nell'allegato 4 dell'OUUS per le bande radioamatoriali non stabilisce larghezze di banda massime ammissibili, ma solo gli intervalli di frequenza, il loro status e la potenza massima del trasmettitore. Tanto più importanti sono il principio della larghezza di banda necessaria e le raccomandazioni sulle larghezze di banda del piano di banda IARU. Tutti i radioamatori e le radioamatrici sono responsabili personalmente del rispetto di queste prescrizioni per le proprie emissioni.

---

Bisogna prestare particolare attenzione alle trasmissioni in prossimità dei limiti delle bande radioamatoriali. Un esempio: supponiamo che un segnale FM occupi una larghezza di banda di $\qty{15}{\kilo\hertz}$ e impostiamo il trasmettitore sul limite inferiore della banda dei $\qty{70}{\centi\meter}$, cioè su $\qty{430}{\mega\hertz}$. Il segnale di trasmissione si trova attorno alla frequenza portante, quindi rispettivamente $\qty{7,5}{\kilo\hertz}$ al di sotto e al di sopra. Si estenderebbe quindi da $\qty{429,9925}{\mega\hertz}$ a $\qty{430,0075}{\mega\hertz}$. Poiché il segnale sarebbe così per metà al di fuori della banda, non possiamo premere il PTT! Dobbiamo quindi, con la FM, ma anche con la AM, mantenere sempre almeno una distanza pari alla metà della larghezza di banda occupata dal limite di banda.

<attention>
[picture:908:n_bandbreite_falsch:Errato – Trasmettere al di fuori dei limiti di banda]
[picture:909:n_bandbreite_richtig:Corretto – Trasmettere all'interno dei limiti di banda]
</attention>

<indepth>
Con la SSB, la situazione al limite di banda è leggermente diversa. Qui il segnale si trova solo su un lato della frequenza portante (soppressa). Con la LSB, il segnale è completamente al di sotto della frequenza portante, con la USB è completamente al di sopra. Quindi, se ad esempio si imposta come frequenza di trasmissione il limite superiore della banda, si potrebbe certamente trasmettere con LSB, poiché l'intero segnale rimane all'interno della banda. Con la USB, tuttavia, non si dovrebbe trasmettere lì, poiché l'intero segnale sarebbe al di fuori della banda.
</indepth>

[picture:10105:n_bandplan_80m:Banda degli 80 m secondo il piano di banda IARU Regione 1 con larghezze di banda massime]

[picture:10104:n_bandplan_20m:Banda dei 20 m secondo il piano di banda IARU Regione 1 con larghezze di banda massime (non consentita per HB3)]

[question:NE305]
[question:BC225]
