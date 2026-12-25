<margin>
[picture:1019:e_frequenzabhängiger_widerstand:Dipendenza dalla frequenza di condensatore e bobina rispetto a una resistenza classica]
[picture:1020:e_herleitung_tiefpass:Derivazione del circuito passa-basso a partire da un partitore di tensione]
</margin>

Nei capitoli sui condensatori e sulle bobine abbiamo già imparato che entrambi i componenti possiedono una resistenza dipendente dalla frequenza. La figura [ref:e_frequenzabhängiger_widerstand] mostra qualitativamente che la resistenza di una resistenza ohmica è indipendente dalla frequenza, mentre la resistenza di un condensatore diminuisce iperbolicamente all'aumentare della frequenza e la resistenza di una bobina aumenta linearmente con la frequenza crescente.

Da questi componenti possono essere costruiti i cosiddetti filtri passivi di frequenza, che ora esamineremo più da vicino. Nella prima parte di questo capitolo ci occupiamo di filtri semplici, cioè passa-alto e passa-basso. Con questi filtri è possibile sopprimere intervalli di frequenza indesiderati al di sopra o al di sotto di una frequenza di taglio. Nella seconda parte ci dedicheremo poi a filtri più complessi, come ad esempio i passa-banda.

Iniziamo con la derivazione di un filtro passa-basso come cosiddetto *circuito RC*. Il punto di partenza nel passo (1) è il circuito di un partitore di tensione, come mostrato nella figura [ref:e_herleitung_tiefpass] e che abbiamo già incontrato. Ricordiamo che per un partitore di tensione vale quanto segue: 

$\frac{U_1}{U_2} = \frac{R_1}{R_2}$

Ciò significa ad esempio: se la resistenza $R_2$ è doppia rispetto alla resistenza $R_1$, allora anche la tensione $U_2$ è doppia rispetto alla tensione $U_1$.

Nel passo (2) sostituiamo la resistenza $R_2$ con il condensatore $C_1$. Successivamente ridisegniamo il circuito nel passo (3) in modo da ottenere la rappresentazione usuale di un filtro passa-basso.

---

Concludiamo: un filtro passa-basso non è inizialmente altro che un partitore di tensione. Pertanto, nel seguito possiamo considerarlo esattamente in questo modo. Nella figura [ref:e_wiederstaende_tiefpass] sono nuovamente rappresentati gli andamenti della resistenza in funzione della frequenza. Consideriamo dapprima le basse frequenze: in questo caso la resistenza del condensatore è elevata, cosicché all'uscita è presente un'alta tensione. All'aumentare della frequenza, la resistenza del condensatore diventa progressivamente minore e, secondo il principio del partitore di tensione, diminuisce anche la tensione d'uscita.

In questo modo si ottiene l'andamento della tensione, come mostrato nella figura [ref:e_tiefpass_frequenzgang]. Con ciò è spiegata anche l'idea centrale del filtro passa-basso: le alte frequenze sono fortemente attenuate, mentre le basse frequenze attraversano il filtro in gran parte indisturbate. Un esempio di applicazione di un filtro passa-basso è l'uso dietro gli amplificatori di trasmissione, per filtrare le armoniche che si presentano a causa delle distorsioni.

<margin>
[picture:1021:e_wiederstaende_tiefpass:Comportamento qualitativo della resistenza nel partitore di tensione passa-basso]
[picture:1024:e_tiefpass_frequenzgang:Andamento qualitativo della tensione $U_\text{A}$ al filtro passa-basso]
</margin>

[question:ED208]
[question:ED201]

<indepth>
La *frequenza di taglio* ($f_\text{g}$) di un filtro passa-basso è la frequenza alla quale il segnale di uscita inizia appena a essere attenuato in modo percettibile. Essa segna quindi la transizione tra la banda di frequenza che viene fatta passare dal filtro in gran parte indisturbata e la banda in cui l'attenuazione aumenta significativamente. Formalmente, la frequenza di taglio è definita in modo che a essa la potenza d'uscita sia scesa alla metà della potenza d'ingresso ($\qty{-3}{\dB}$). Poiché la potenza è proporzionale al quadrato della tensione, ciò corrisponde a una diminuzione della tensione d'uscita a circa $\qty{70}{\percent}$ del suo valore originale ($\frac{1}{\sqrt{2}}$). Nella pratica, la frequenza di taglio si riconosce quindi spesso nel punto in cui la tensione d'uscita diventa significativamente minore e la risposta in frequenza inizia a «piegarsi». Al di sotto della frequenza di taglio, le basse frequenze vengono trasmesse quasi inalterate; al di sopra della frequenza di taglio, le frequenze più alte vengono progressivamente attenuate.
</indepth>

---

In un filtro passa-alto, invece, le basse frequenze sono fortemente attenuate, mentre le alte frequenze attraversano questo filtro quasi senza attenuazione. Ciò si ottiene scambiando il condensatore e la resistenza come mostrato nella figura [ref:e_wiederstaende_hochpass]. La risposta in frequenza di un filtro passa-alto è mostrata qualitativamente nella figura [ref:e_hochpass_frequenzgang]. Un esempio di applicazione per un filtro passa-alto è il suo utilizzo in un diplexer d'antenna, ad esempio per filtrare la gamma delle onde corte prima di un ricevitore VHF/UHF, al fine di evitare interferenze dovute all'operatività in onde corte.

<margin>
[picture:1025:e_wiederstaende_hochpass:Comportamento qualitativo della resistenza nel partitore di tensione passa-alto]
[picture:1022:e_hochpass_frequenzgang:Andamento qualitativo della tensione $U_\text{A}$ nel filtro passa-alto]
</margin>

[question:ED211]
[question:ED202]

---

I semplici circuiti RC hanno lo svantaggio che le loro pendenze nella regione di transizione sono piuttosto piatte. Inoltre, l'impedenza minima di un filtro passa-basso RC è determinata dalla resistenza $R$. Tuttavia, la resistenza $R$ può essere sostituita da una bobina, che si comporta in modo opposto a un condensatore in funzione della frequenza. Pertanto, è naturale combinare bobine e condensatori per realizzare filtri passa-alto e passa-basso.
A *frequenze elevate, la reattanza della bobina è alta*, mentre quella del condensatore è bassa.
A *frequenze basse, la reattanza della bobina è bassa*, mentre quella del condensatore è alta.
A seconda del componente su cui viene misurata la tensione d’uscita, si ottiene un filtro passa-alto o passa-basso. Ricordando che la reattanza della bobina $X_\text{L}$ è anch'essa alta ad alta frequenza, si può identificare rapidamente un circuito come passa-alto o passa-basso osservando su quale componente viene misurata la tensione d’uscita.

<tip>
Anche per i circuiti con condensatore e bobina vale la seguente semplice regola: se nel ramo superiore del partitore di tensione c'è una *H* dritta – come in *H*ochpass (filtro passa-alto), allora si tratta di un filtro passa-alto. Se invece nel ramo superiore c'è una resistenza o una bobina, si tratta di un filtro passa-basso.
[picture:1023:e_hochpass_tipp:Suggerimento per ricordare]
</tip>

[question:ED209]
[question:ED212]

---

Le domande seguenti riguardano un'applicazione pratica dei nostri filtri. Naturalmente, in un circuito possono essere utilizzati anche più componenti dipendenti dalla frequenza, in modo che la transizione nella regione della frequenza di taglio diventi più ripida. Quali circuiti vengono utilizzati nelle due domande seguenti, dovresti ora essere in grado di riconoscerlo facilmente con il suggerimento menzionato.

[question:ED210]
[question:ED213] 

Un altro esempio pratico di concatenazione di induttori e condensatori come filtro è il diplexer spiegato a margine. 

<indepth>
*Esempio pratico Diplexer:* I filtri passa-alto e passa-basso passivi sono utilizzati anche nei divisori di frequenza. Nell'esempio sottostante si vede un circuito per un cosiddetto diplexer per $\qty{2}{\meter}$ e $\qty{70}{\centi\meter}$. Questo può essere utilizzato, ad esempio, per collegare un apparecchio radio per $\qty{2}{\meter}$ e uno per $\qty{70}{\centi\meter}$ a un'antenna comune dual-band. Viceversa, si potrebbero anche utilizzare antenne separate per $\qty{2}{\meter}$ e $\qty{70}{\centi\meter}$ su un apparecchio VHF/UHF dual-band, ad esempio per utilizzare un'antenna omnidirezionale per la comunicazione diretta in $\qty{2}{\meter}$ e un'antenna direzionale per la comunicazione via ripetitore in $\qty{70}{\centi\meter}$. 
Prima dell'uscita per $\qty{2}{\meter}$ si vede un filtro passa-basso, prima dell'uscita per $\qty{70}{\centi\meter}$ un filtro passa-alto - ciascuno combinato da 5 componenti dipendenti dalla frequenza. 
[picture:939:e_circuit_diplexer:Schema circuitale diplexer $\qty{2}{\meter}$/$\qty{70}{\centi\meter}$]
[photo:171:e_example_diplexer:Esempio di realizzazione]
</indepth>

<indepth>
*Due termini simili, ma che significano cose diverse:*
  
Un *diplexer* separa o combina diverse bande di frequenza, come descritto sopra. 

Un *duplexer* consente la trasmissione e la ricezione simultanee sulla stessa antenna, anche se il trasmettitore e il ricevitore operano su frequenze vicine, come nei relè FM. In Svizzera, il [gruppo UHF HB9UF](https://www.hb9uf.ch/), tra altri operatori, gestisce tali relè (in inglese *repeater*).

</indepth>

<indepth>
[photo:320:e_tiefpass_selbstbau:Filtro passa-basso autocostruito]
I filtri sopra menzionati possono naturalmente essere calcolati e costruiti autonomamente per tutte le gamme di frequenza. Nella raccolta di formule si trovano le formule necessarie, e ovviamente esistono anche molti progetti di costruzione e programmi di calcolo. Le bobine necessarie possono spesso essere facilmente realizzate in proprio. Per piccoli valori di induttanza, basta una piccola scorta di filo smaltato in rame da $\qty{0,8}{\milli\meter}$ per bobine ad aria stabili. Per grandi valori di induttanza, ad esempio per le bande delle onde corte, si può utilizzare filo smaltato in rame da $\qty{0,2}{\milli\meter}$ e materiale per nuclei con corrispondenti valori di $A_\text{L}$, per poter produrre autonomamente i valori corretti in qualsiasi momento. Le dimensioni necessarie, gli avvolgimenti, ecc. si possono generalmente ricavare facilmente tramite la raccolta di formule, progetti di costruzione o programmi di calcolo.
</indepth>  

---

Ora abbiamo conosciuto semplici reti RC e LC come filtri passa-alto e passa-basso. Tuttavia, da condensatori e bobine si possono realizzare ulteriori tipi di filtro che vanno oltre i semplici passa-alto e passa-basso. Questi li esamineremo più in dettaglio nella seconda parte, ovvero i cosiddetti *circuiti oscillanti*.

<margin>
[picture:1026:e_rp_schwingkreis:(a) circuito risonante serie (b) circuito risonante parallelo]
</margin>

Nei circuiti risonanti, la bobina e il condensatore vengono disposti – a seconda dell'effetto filtrante desiderato – in modo che a una determinata frequenza si presenti una resistenza particolarmente alta o particolarmente bassa. In questo modo, le frequenze al di sopra o al di sotto di questa frequenza vengono attenuate o lasciate passare in modo mirato.

La disposizione della bobina e del condensatore può avvenire in serie o in parallelo. Si distinguono quindi circuiti risonanti serie (a) e circuiti risonanti parallelo (b), come mostrato nella figura [ref:e_rp_schwingkreis].

---

Se si collegano una bobina e un condensatore in parallelo e si applica, ad esempio, un impulso rettangolare a questa disposizione, essa inizia a oscillare. Il condensatore carico ha ora immagazzinato energia nel campo elettrico, che però si scarica attraverso la bobina. A causa del flusso di corrente attraverso la bobina, si forma un campo magnetico al suo interno, che inizialmente oppone una resistenza al flusso di corrente. Tuttavia, una volta che il campo magnetico è stato formato, il condensatore si scarica completamente. L'energia è ora immagazzinata nel campo magnetico della bobina. Poiché il condensatore non può scaricarsi ulteriormente e non può mantenere il flusso di corrente, il campo magnetico non può essere mantenuto. Il campo magnetico della bobina si scarica e genera una tensione nella direzione opposta. Questa tensione carica ora il condensatore nella direzione opposta, finché il campo magnetico nella bobina non si è dissipato e non può più opporre resistenza al campo elettrico nel condensatore. Il processo ricomincia poi da capo.

<margin>
[include:applet_schwingkreis]
</margin>

---

Per questo motivo si parla di un circuito oscillante. La frequenza con cui questo circuito oscillante oscilla viene definita frequenza di risonanza ($f_0$). È paragonabile alla frequenza di risonanza di un diapason che viene messo in oscillazione da un colpo. In condizioni di risonanza, le reattanze della bobina $X_\text{L}$ e del condensatore $X_\text{C}$ sono uguali. Tali circuiti oscillanti possono essere utilizzati, da un lato, per la generazione di oscillazioni, aspetto che esamineremo più in dettaglio nel capitolo sugli oscillatori. Dall'altro, possono anche essere impiegati come filtri – e questo è proprio l'argomento di questo capitolo.

<margin>
[picture:1037:e_rsk_frequenzgang:Risposta in frequenza qualitativa di un circuito oscillante serie]
</margin>

---

In un *circuito risonante serie* o *risonatore serie* come nella figura [ref:e_rp_schwingkreis]a, in condizioni di risonanza la resistenza totale è minima. La figura [ref:e_rsk_frequenzgang] mostra la risposta in frequenza. Alle frequenze superiori alla frequenza di risonanza, la resistenza della bobina aumenta, facendo salire anche la resistenza totale del circuito risonante serie. Lo stesso accade alle frequenze inferiori alla frequenza di risonanza, ma qui è la resistenza del condensatore ad essere elevata. Nei circuiti risonanti serie, quindi, la resistenza è minima alla frequenza di risonanza. A causa del collegamento in serie, alle frequenze lontane dalla frequenza di risonanza, il componente con la resistenza maggiore determina l'impedenza del circuito risonante.

<indepth>
La risposta in frequenza in ampiezza di un circuito risonante serie composto da una resistenza, una bobina e un condensatore si calcola con la seguente formula:
  
$Z = \sqrt{R^2+\left(X_\text{L} - X_\text{C}\right)^2}$
  
In condizioni di risonanza, quando $X_\text{C}$ = $X_\text{L}$, rimane solo la resistenza $R$. Nel caso ideale, se $R=\qty{0}{\ohm}$, la resistenza totale è addirittura zero. Sostituendo i valori di $X_\text{L}$ e $X_\text{C}$, otteniamo:
  
$Z = \sqrt{R^2+\left(2\pi f \cdot L~-~\frac{1}{2\pi f \cdot C} \right)^2}$
  
Nella formula si può vedere molto bene la risposta in frequenza della figura [ref:e_rsk_frequenzgang]: se si fa tendere la frequenza a $\qty{0}{\hertz}$, la parte della bobina scompare e agisce solo il condensatore. Se invece si fa tendere la frequenza all'infinito, agisce solo la bobina e la parte del condensatore svanisce.
  
Si può addirittura calcolare la frequenza di risonanza. Se vale $X_\text{L} = X_\text{C}$, si può risolvere la formula rispetto a $f$:
  
$2\pi f \cdot L = \frac{1}{2\pi f \cdot C}$
  
Così si ottiene la formula: 
  
$f_0 = \frac{1}{2\pi \sqrt{L\cdot C}}$
  
La derivazione esatta delle formule può essere letta, ad esempio, su [Wikipedia](https://de.wikipedia.org/wiki/Schwingkreis). A questo punto va menzionato che tutte le risposte in frequenza sono registrate qualitativamente e nella realtà potrebbero apparire leggermente diverse.
</indepth>

[question:ED205]

---

Se si collegano un condensatore e una bobina in un *circuito oscillante parallelo*, come nella figura [ref:e_rp_schwingkreis]b, il comportamento è invece esattamente opposto: la resistenza *$Z$* è molto alta alla frequenza di risonanza, cfr. figura [ref:e_psk_frequenzgang]. Tuttavia, a frequenze superiori alla frequenza di risonanza, il condensatore ha una bassa resistenza, quindi la resistenza di questo circuito oscillante diminuisce. A frequenze inferiori alla frequenza di risonanza, invece, la bobina ha una bassa resistenza, quindi anche a frequenze più basse la resistenza del circuito oscillante diminuisce.
Nei circuiti oscillanti paralleli, quindi, la resistenza è massima alla frequenza di risonanza. A frequenze lontane dalla frequenza di risonanza, è il componente con la resistenza minore a determinare l'impedenza del circuito oscillante parallelo.

<margin>
[picture:1036:e_psk_frequenzgang:Risposta in frequenza qualitativa di un circuito oscillante parallelo]
</margin>

[question:ED206] 
[question:ED207]

% TODO ////

A seconda di come i circuiti risonanti in parallelo e in serie vengono utilizzati nel percorso del segnale, è possibile attenuare o filtrare determinate gamme di frequenza. Per questo vogliamo utilizzare nuovamente il nostro approccio del partitore di tensione.

---

Iniziamo con i circuiti per le *bande di soppressione*. Ci sono due modi per costruirle come partitore di tensione: primo, il *circuito trappola* (cfr. figura [ref:e_saugkreis]) e secondo, il *circuito trappola* (cfr. figura [ref:e_sperrkreis]). Nelle figure sono mostrate rispettivamente la resistenza dipendente dalla frequenza e la tensione d’uscita. Utilizzando le nostre regole note per il partitore di tensione, queste relazioni possono essere derivate e comprese in modo del tutto analogico ai circuiti RC trattati in precedenza. Poiché i circuiti risonanti in parallelo hanno un’alta resistenza in risonanza, possono essere ben utilizzati come circuito trappola in serie nel percorso del segnale. Oppure si utilizza la bassa resistenza di risonanza di un circuito risonante in serie in parallelo al percorso del segnale come circuito trappola. Spesso, però, anche qui vengono utilizzati entrambi in combinazione. Un’applicazione per le bande di soppressione è, ad esempio, la soppressione di singole gamme di frequenza, per esempio quando una stazione radio FM vicina disturba la ricezione.

[question:ED204]
[question:ED214] 
[question:ED215]

<margin>
[picture:1038:e_saugkreis:Andamenti qualitativi in frequenza di un circuito assorbitore]
[picture:1040:e_sperrkreis:Andamenti qualitativi in frequenza di un circuito risonante serie]
</margin>

---

La seconda categoria di *circuiti* che si possono sviluppare dai circuiti risonanti sono i *filtri passa-banda*. Anche qui ci sono due modi per costruirli come *partitore di tensione*: primo, il *circuito risonante parallelo* (cfr. figura [ref:e_leitkreis]) e secondo, il *filtro passa-banda* (cfr. figura [ref:e_bandpass]). Anche qui la derivazione avviene come di consueto attraverso il comportamento di un partitore di tensione. Per un filtro passa-banda si mettono circuiti risonanti paralleli in parallelo al percorso del segnale, poiché questi hanno una bassa *resistenza* per frequenze lontane dalla risonanza e quindi, per così dire, le «cortocircuitano». Un circuito risonante serie in serie nel percorso del segnale provoca un'ulteriore *attenuazione* al di fuori della risonanza, mentre alla *frequenza* desiderata presenta una bassa resistenza.

[question:ED203]

<margin>
[picture:1039:e_leitkreis:Andamenti qualitativi della frequenza di un circuito risonante]
[picture:1041:e_bandpass:Andamenti qualitativi della frequenza di un filtro passa banda]
</margin>

Un esempio ovvio di applicazione per i filtri passa banda è il loro utilizzo nei ricevitori, dove è necessaria una pre-filtrazione di determinate bande di frequenza. In questo caso si utilizza un filtro che lascia passare solo una banda di frequenza desiderata, mentre tutte le altre frequenze vengono attenuate. Tali filtri passa banda si trovano quindi in quasi ogni ricevitore, spesso anche separatamente per ogni singola banda delle onde corte. Progettati per potenze corrispondentemente elevate, i filtri passa banda sono utilizzati anche nel funzionamento in trasmissione, ad esempio durante contest comuni o fieldday, per minimizzare le interferenze reciproche tra stazioni vicine.

Per costruire filtri passa banda e soppressori di banda, si possono quindi utilizzare sia circuiti oscillanti in serie che in parallelo. È cruciale notare come si comportano i rispettivi circuiti oscillanti in caso di risonanza. In base al loro comportamento, questi possono essere collocati in serie nel o in parallelo al percorso del segnale - eventualmente anche combinati più volte tra loro.

Nei filtri si possono utilizzare solo determinati tipi adatti di condensatori.
I condensatori elettrolitici, ad esempio, non sono adatti per circuiti RF, poiché la loro capacità è fortemente dipendente dalla frequenza e, inoltre, presentano un'elevata resistenza interna alle alte frequenze. I condensatori a film, invece, non sono adatti perché, a causa dei loro avvolgimenti (autoinduttanza), sono fortemente dipendenti dalla frequenza, specialmente a partire dalla gamma delle onde corte, e hanno un basso fattore di qualità.
I condensatori ceramici, al contrario, hanno solo piccole perdite e la capacità è poco dipendente dalla frequenza e dalla temperatura. Inoltre, questi sono facilmente reperibili anche per alte tensioni.
Sono adatti anche i condensatori costituiti da piastre e aria come isolante, che si incontrano più comunemente come condensatori variabili. Per alte tensioni, i condensatori variabili sono utilizzati anche negli accordatori d'antenna.

[question:ED216]
