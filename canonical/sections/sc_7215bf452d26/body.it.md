Nella sezione [sec:dipol] abbiamo trattato il dipolo come forma base di tutte le antenne. Il dipolo a semionda irradia onde radio perpendicolarmente alla direzione del filo. Altre forme di antenna possono irradiare le loro onde radio preferenzialmente in una o più direzioni a seconda della costruzione, e meno in altre direzioni:
* Un'antenna Groundplane irradia in tutte le direzioni cardinali in modo quasi uniforme, ma non verso l'alto o il basso.
* In un'antenna Yagi-Uda, le onde radio vengono concentrate in un fascio in avanti come in una torcia e ridotte in tutte le altre direzioni.

---

<law>
I valori limite che un impianto trasmittente deve rispettare sono stabiliti nell'Ordinanza sulla protezione dalle radiazioni non ionizzanti
([ORNI](https://www.fedlex.admin.ch/eli/cc/2000/38/de)). L'*ORNI* è piuttosto estesa e riguarda anche i servizi di radiocomunicazione commerciali. Pertanto, qui è riassunto ciò che è rilevante per gli impianti radioamatoriali:

*Valori limite per gli impianti di antenne radioamatoriali* 

Gli impianti di antenne radioamatoriali devono rispettare i *valori limite di immissione* dell'ORNI. A seconda della frequenza, questi sono compresi tra $\qty{28}{\volt\per\meter}$ e $\qty{87}{\volt\per\meter}$.
Per il calcolo delle distanze da rispettare, nell'area membri dell'USKA sono disponibili programmi adatti o fogli Excel:

[Strumenti per il calcolo ORNI](https://uska.ch/de/mitglieder/antennen/emissions-berechnung/)

[Diventa ora membro dell'USKA!](https://uska.ch/de/uska-beitreten/)

Inoltre, *nessun valore limite di impianto* deve essere rispettato, purché la durata di funzionamento sia *inferiore a 800 ore all'anno*. Questo è praticamente sempre il caso nelle applicazioni radioamatoriali. Se un impianto di antenne trasmette eccezionalmente di più, deve rispettare un valore limite di impianto in luoghi con utilizzo sensibile (OMEN). Questo è di $\qty{8,5}{\volt\per\meter}$ per i trasmettitori a onde lunghe e medie e di $\qty{3,0}{\volt\per\meter}$ per tutte le altre bande di frequenza.
[Citazione della fonte](https://www.bafu.admin.ch/de/amateurfunk-als-elektrosmog-quelle)

Come *luoghi con utilizzo sensibile* (OMEN) si intendono i luoghi in cui le persone soggiornano regolarmente per lunghi periodi.
</law>

---

I valori limite dell'ORNI devono essere rispettati da un impianto trasmittente in ogni direzione. Se a una certa distanza dall'antenna i valori limite sono rispettati nella direzione in cui irradia più fortemente, allora saranno rispettati alla stessa distanza anche in tutte le altre direzioni. Pertanto, siamo particolarmente interessati alla direzione dell'irradiazione più forte. Questa è chiamata *direzione del lobo principale*.

---

Quanto fortemente un'antenna irradia nella sua direzione del lobo principale è espresso dal *fattore di guadagno* riferito al dipolo a semionda. Questo indica quanto meglio un'antenna irradia nella rispettiva direzione del lobo principale rispetto a un dipolo a semionda. Un fattore di guadagno di $\num{2}$ rispetto al dipolo a semionda significa, ad esempio, che un'antenna nella direzione del lobo principale irradia con un’intensità doppia di un dipolo a semionda nella sua direzione del lobo principale.

<indepth>
Invece del fattore di guadagno delle antenne, viene spesso indicato il «guadagno in decibel ($\unit{\dB}$)». L'unità decibel è trattata nella sezione [sec:dezibel_1].
</indepth>

---

Per specificare ora quanto irradia un'antenna concreta nella direzione del lobo principale quando si immette una determinata potenza di trasmissione, si moltiplica la potenza di trasmissione per il fattore di guadagno riferito al dipolo a semionda. Si ottiene così la *potenza irradiata effettiva*, solitamente abbreviata come ERP (dall'inglese «effective radiated power»). Se immettiamo, ad esempio, una potenza di trasmissione di $\qty{5}{\watt}$ in un'antenna con un fattore di guadagno di $\num{2}$ rispetto al dipolo a semionda, si ottiene una potenza irradiata di $\qty{10}{\watt}$ ERP.

<margin>
La potenza irradiata effettiva (ERP) può anche essere immaginata così: è la potenza che si dovrebbe immettere in un dipolo a semionda affinché questo irradi nella sua direzione del lobo principale con la stessa intensità dell'antenna considerata.
</margin>

Le antenne direttive possono avere fattori di guadagno molto più grandi. Un'antenna Yagi-Uda a 9 elementi può facilmente raggiungere, ad esempio, un fattore di guadagno di $\num{10}$ o più rispetto al dipolo a semionda. Se si immette in un'antenna del genere, ad esempio, $\qty{100}{\watt}$, la potenza irradiata è già di $\qty{1000}{\watt}$ ERP o più!

[question:NG401]
