<margin>
[picture:1019:e_frequenzabhängiger_widerstand:Dipendenza dalla frequenza di condensatore e bobina rispetto a una resistenza classica]
[picture:1020:e_herleitung_tiefpass:Derivazione del circuito passa-basso partendo da un partitore di tensione]
</margin>

Nei capitoli sui condensatori e sulle bobine abbiamo già imparato che entrambi i componenti possiedono una resistenza dipendente dalla frequenza. La figura [ref:e_frequenzabhängiger_widerstand] mostra qualitativamente che la resistenza di una resistenza ohmica è indipendente dalla frequenza, mentre la resistenza di un condensatore diminuisce iperbolicamente all'aumentare della frequenza e la resistenza di una bobina aumenta linearmente con la frequenza.

Da questi componenti è possibile costruire i cosiddetti filtri passivi di frequenza, che esamineremo ora più da vicino. Nella prima parte di questo capitolo ci occuperemo di filtri semplici, cioè passa-alto e passa-basso. Con questi filtri è possibile sopprimere intervalli di frequenza indesiderati al di sopra o al di sotto di una frequenza di taglio. Nella seconda parte ci dedicheremo poi a filtri più complessi, come ad esempio i passa-banda.

Iniziamo con la derivazione di un passa-basso come cosiddetto *circuito RC*. Il punto di partenza è, nel passo (1), il circuito di un partitore di tensione, come rappresentato nella figura [ref:e_herleitung_tiefpass] e che abbiamo già conosciuto. Ricordiamo che per un partitore di tensione vale quanto segue: 

$\frac{U_1}{U_2} = \frac{R_1}{R_2}$

Ciò significa, ad esempio: se la resistenza $R_2$ è doppia rispetto alla resistenza $R_1$, allora anche la tensione $U_2$ è doppia rispetto alla tensione $U_1$.

Nel passo (2) sostituiamo la resistenza $R_2$ con il condensatore $C_1$. Successivamente, nel passo (3), ridisegniamo leggermente il circuito per ottenere la rappresentazione usuale di un filtro passa-basso.

---

Concludiamo: un filtro passa-basso inizialmente non è altro che un partitore di tensione. Pertanto, nel seguito possiamo considerarlo esattamente in questo modo. Nella figura [ref:e_wiederstaende_tiefpass] sono nuovamente rappresentati gli andamenti delle resistenze in funzione della frequenza. Consideriamo dapprima le basse frequenze: in questo caso, la resistenza del condensatore è elevata, quindi all'uscita è presente un'alta tensione. All'aumentare della frequenza, la resistenza del condensatore diventa progressivamente più piccola e, secondo il principio del partitore di tensione, anche la tensione d’uscita diminuisce.

In questo modo si ottiene l'andamento della tensione, come mostrato nella figura [ref:e_tiefpass_frequenzgang]. Con ciò è spiegata anche l'idea centrale del filtro passa-basso: le alte frequenze sono fortemente attenuate, mentre le basse frequenze attraversano il filtro in gran parte indisturbate. Un esempio di applicazione di un filtro passa-basso è l'uso dietro gli amplificatori di trasmissione, per filtrare le armoniche che si presentano a causa delle distorsioni.

<margin>
[picture:1021:e_wiederstaende_tiefpass:Comportamento qualitativo della resistenza nel partitore di tensione passa-basso]
[picture:1024:e_tiefpass_frequenzgang:Andamento qualitativo della tensione $U_\text{A}$ nel filtro passa-basso]
</margin>

[question:ED208]
[question:ED201]

<indepth>
La *frequenza di taglio* ($f_\text{g}$) di un filtro passa-basso è la frequenza alla quale il segnale di uscita inizia appena a essere attenuato in modo percettibile. Essa segna quindi la transizione tra la banda di frequenza che viene fatta passare dal filtro in gran parte indisturbata e la banda in cui l'attenuazione aumenta sensibilmente. Formalmente, la frequenza di taglio è definita in modo tale che alla stessa la potenza d’uscita sia scesa alla metà della potenza d’ingresso ($\qty{-3}{\dB}$). Poiché la potenza è proporzionale al quadrato della tensione, ciò corrisponde a una diminuzione della tensione d’uscita a circa $\qty{70}{\percent}$ del suo valore originale ($\frac{1}{\sqrt{2}}$). Nella pratica, si riconosce quindi spesso la frequenza di taglio nel punto in cui la tensione d’uscita diventa sensibilmente più piccola e la risposta in frequenza inizia a «scendere bruscamente». Al di sotto della frequenza di taglio, le basse frequenze vengono trasmesse quasi inalterate; al di sopra della frequenza di taglio, le frequenze più alte vengono progressivamente attenuate.
</indepth>

---

In un filtro passa-alto, invece, le basse frequenze sono fortemente attenuate, mentre le alte frequenze attraversano questo filtro quasi senza attenuazione. Ciò si ottiene scambiando il condensatore e la resistenza come mostrato nella figura [ref:e_wiederstaende_hochpass]. La risposta in frequenza di un filtro passa-alto è mostrata qualitativamente nella figura [ref:e_hochpass_frequenzgang]. Un esempio di applicazione per un filtro passa-alto è il suo utilizzo in un separatore d'antenna, ad esempio per filtrare la gamma delle onde corte prima di un ricevitore VHF/UHF, per evitare interferenze dovute a trasmissioni in onde corte.

<margin>
[picture:1025:e_wiederstaende_hochpass:Comportamento qualitativo della resistenza nel partitore di tensione passa-alto]
[picture:1022:e_hochpass_frequenzgang:Andamento qualitativo della tensione $U_\text{A}$ nel filtro passa-alto]
</margin>

[question:ED211]
[question:ED202]

---

I semplici circuiti RC hanno lo svantaggio che le loro pendenze nella regione di transizione sono piuttosto piatte. Inoltre, l'impedenza minima di un filtro passa-basso RC è determinata dalla resistenza $R$. Tuttavia, la resistenza $R$ può essere sostituita da una bobina, che si comporta in modo opposto a un condensatore rispetto alla frequenza. Pertanto, è naturale combinare bobine e condensatori per realizzare filtri passa-alto e passa-basso.
*Ad alte frequenze, la reattanza della bobina è alta*, mentre quella del condensatore è bassa.
*A basse frequenze, la reattanza della bobina è bassa*, mentre quella del condensatore è alta.
A seconda del componente su cui viene misurata la tensione d’uscita, si ottiene un filtro passa-alto o passa-basso. Ricordando che la reattanza induttiva $X_\text{L}$ è anch'essa alta ad alta frequenza, è possibile identificare rapidamente un circuito come passa-alto o passa-basso osservando su quale componente viene misurata la tensione d’uscita.

<tip>
Anche per i circuiti con condensatore e bobina vale la seguente semplice regola: se nel ramo superiore del partitore di tensione c'è una *H* dritta – come in *H*ochpass (filtro passa-alto), allora si tratta di un filtro passa-alto. Se invece nel ramo superiore c'è una resistenza o una bobina, si tratta di un filtro passa-basso.
[picture:1023:e_hochpass_tipp:Suggerimento per ricordare]
</tip>

[question:ED209]
[question:ED212]

---

Nelle seguenti domande si tratta di un'applicazione pratica dei nostri filtri. Naturalmente, in un circuito possono essere utilizzati anche più componenti dipendenti dalla frequenza, in modo che la transizione nella regione della frequenza di taglio diventi più ripida. Quali circuiti vengono utilizzati nelle seguenti due domande, ora dovresti essere in grado di riconoscerlo facilmente con il suggerimento menzionato.

[question:ED210]
[question:ED213]

Un altro esempio pratico di una concatenazione di bobine e condensatori come filtro è il diplexer spiegato a margine. 

<indepth>
*Esempio pratico Diplexer:* I filtri passa-alto e passa-basso passivi sono utilizzati anche nei divisori di frequenza. Nell'esempio sottostante si vede un circuito per un cosiddetto diplexer per $\qty{2}{\meter}$ e $\qty{70}{\centi\meter}$. Questo può essere utilizzato, ad esempio, per collegare un apparecchio radio per $\qty{2}{\meter}$ e uno per $\qty{70}{\centi\meter}$ a un'antenna comune per due bande. Viceversa, si potrebbero anche utilizzare antenne separate per $\qty{2}{\meter}$ e $\qty{70}{\centi\meter}$ su un apparecchio VHF/UHF per due bande, per esempio per utilizzare un'antenna omnidirezionale per la radio diretta su $\qty{2}{\meter}$ e un'antenna direzionale per le trasmissioni via relè su $\qty{70}{\centi\meter}$. 
Prima dell'uscita per $\qty{2}{\meter}$ si vede un filtro passa-basso, prima dell'uscita per $\qty{70}{\centi\meter}$ un filtro passa-alto - ciascuno combinato da 5 componenti dipendenti dalla frequenza. 
[picture:939:e_circuit_diplexer:Schema circuitale del diplexer per $\qty{2}{\meter}$/$\qty{70}{\centi\meter}$]
[photo:171:e_example_diplexer:Esempio di realizzazione]
</indepth>

<indepth>
*Due termini simili, ma con significati diversi:*
  
Un *diplexer* separa o combina diverse gamme di frequenza, come descritto sopra. 

Un *duplexer* consente la trasmissione e la ricezione simultanee sulla stessa antenna, anche se il trasmettitore e il ricevitore operano su frequenze vicine, come nei relè FM. In Svizzera, il [gruppo UHF HB9UF](https://www.hb9uf.ch/) gestisce, tra gli altri, tali relè (in inglese *repeater*).

</indepth>

<indepth>
[photo:320:e_tiefpass_selbstbau:Filtro passa-basso autocostruito]
I filtri sopra menzionati possono naturalmente essere calcolati e costruiti autonomamente per tutte le gamme di frequenza. Nella raccolta di formule si trovano le formule necessarie, e naturalmente esistono anche molti suggerimenti di costruzione e programmi di calcolo. Le bobine necessarie possono spesso essere facilmente realizzate da soli. Per piccoli valori di induttanza, basta una piccola scorta di filo di rame smaltato da $\qty{0,8}{\milli\meter}$ per bobine ad aria stabili. Per grandi valori di induttanza, ad esempio per le gamme delle onde corte, si può utilizzare filo di rame smaltato da $\qty{0,2}{\milli\meter}$ e materiale per nuclei con corrispondenti valori $A_\text{L}$ per poter produrre autonomamente i valori corretti in qualsiasi momento. Le dimensioni necessarie, il numero di spire, ecc. si possono generalmente ottenere facilmente anche tramite raccolte di formule, suggerimenti di costruzione o programmi di calcolo.
</indepth>  

---

Ora abbiamo conosciuto semplici reti RC e LC come filtri passa-alto e passa-basso. Tuttavia, da condensatori e bobine si possono realizzare ulteriori tipi di filtri che vanno oltre i semplici passa-alto e passa-basso. Nel secondo parte li esamineremo più da vicino, ovvero i cosiddetti *circuiti oscillanti*.

<margin>
[picture:1026:e_rp_schwingkreis:(a) Circuito oscillante serie (b) Circuito oscillante parallelo]
</margin>

Nei circuiti risonanti, la bobina e il condensatore – a seconda dell'effetto di filtro desiderato – vengono disposti in modo che a una determinata frequenza si presenti una resistenza particolarmente alta o particolarmente bassa. In questo modo, le frequenze al di sopra o al di sotto di questa frequenza vengono attenuate o lasciate passare in modo mirato.

La disposizione della bobina e del condensatore può avvenire in serie o in parallelo. Si distinguono quindi circuiti risonanti serie (a) e circuiti risonanti parallelo (b), come mostrato nella figura [ref:e_rp_schwingkreis].

---

Se si collegano in parallelo una bobina e un condensatore e si applica, ad esempio, un impulso rettangolare a questa configurazione, essa inizia a oscillare. Il condensatore carico ha ora immagazzinato energia nel campo elettrico, che però si scarica attraverso la bobina. A causa del flusso di corrente attraverso la bobina, si forma in essa un campo magnetico, che inizialmente oppone una resistenza al flusso di corrente. Tuttavia, una volta che il campo magnetico è stato stabilito, il condensatore si scarica completamente. L'energia è ora immagazzinata nel campo magnetico della bobina. Poiché il condensatore non può scaricarsi ulteriormente e non può mantenere il flusso di corrente, il campo magnetico non può essere mantenuto. Il campo magnetico della bobina si scarica e genera una tensione nella direzione opposta. Questa tensione ora carica il condensatore nella direzione opposta, finché il campo magnetico nella bobina non si è dissipato e non può più opporre resistenza al campo elettrico nel condensatore. Il processo quindi ricomincia.

<margin>
[include:applet_schwingkreis]
</margin>

---

Per questo motivo si parla di circuito oscillante. La frequenza con cui questo circuito oscillante oscilla è chiamata frequenza di risonanza ($f_0$). È paragonabile alla frequenza di risonanza di un diapason che viene messo in oscillazione da un colpo. In condizioni di risonanza, le resistenze della bobina $X_\text{L}$ e del condensatore $X_\text{C}$ sono uguali. Tali circuiti oscillanti possono essere utilizzati, da un lato, per la generazione di oscillazioni, cosa che esamineremo più in dettaglio nel capitolo sugli oscillatori. Dall'altro, possono anche essere impiegati come filtri – e questo è esattamente l'argomento di questo capitolo.

<margin>
[picture:1037:e_rsk_frequenzgang:Risposta in frequenza qualitativa di un circuito oscillante serie]
</margin>

---

In un *circuito oscillante serie* o *circuito oscillante in serie* come nella figura [ref:e_rp_schwingkreis]a, in condizioni di risonanza la *resistenza totale* è minima. La figura [ref:e_rsk_frequenzgang] mostra la *risposta in frequenza*. A frequenze superiori alla *frequenza di risonanza*, la *resistenza* della bobina aumenta, facendo salire anche la *resistenza totale* del circuito oscillante serie. Lo stesso accade a frequenze inferiori alla frequenza di risonanza, dove però è la *resistenza* del *condensatore* ad essere elevata. Nei circuiti oscillanti serie, quindi, la *resistenza* è minima alla frequenza di risonanza. A causa del collegamento in serie, per frequenze lontane dalla frequenza di risonanza, è il *componente* con la *resistenza* maggiore a determinare l'impedenza del circuito oscillante.

<indepth>
La risposta in frequenza in ampiezza di un circuito risonante serie composto da una resistenza, una bobina e un condensatore si calcola con la seguente formula:
  
$Z = \sqrt{R^2+\left(X_\text{L} - X_\text{C}\right)^2}$
  
In risonanza, quando $X_\text{C}$ = $X_\text{L}$, rimane solo la resistenza $R$. Nel caso ideale, se $R=\qty{0}{\ohm}$, la resistenza totale è addirittura zero. Sostituendo i valori per $X_\text{L}$ e $X_\text{C}$, otteniamo:
  
$Z = \sqrt{R^2+\left(2\pi f \cdot L~-~\frac{1}{2\pi f \cdot C} \right)^2}$
  
Nella formula si può vedere molto bene l'andamento della risposta in frequenza della figura [ref:e_rsk_frequenzgang]: se si fa tendere la frequenza a $\qty{0}{\hertz}$, allora la parte della bobina scompare e agisce solo il condensatore. Se invece si fa tendere la frequenza all'infinito, allora agisce solo la bobina e la parte del condensatore svanisce.
  
Si può persino calcolare la frequenza di risonanza. Se $X_\text{L} = X_\text{C}$, si può risolvere la formula per $f$:
  
$2\pi f \cdot L = \frac{1}{2\pi f \cdot C}$
  
Da ciò si ottiene la formula: 
  
$f_0 = \frac{1}{2\pi \sqrt{L\cdot C}}$
  
La derivazione esatta delle formule può essere letta, ad esempio, su [Wikipedia](https://de.wikipedia.org/wiki/Schwingkreis). A questo punto va menzionato che tutte le risposte in frequenza sono tracciate qualitativamente e nella realtà potrebbero apparire leggermente diverse.
</indepth>

[question:ED205]

---

Se si collegano un condensatore e una bobina per formare un *circuito risonante parallelo*, come nella figura [ref:e_rp_schwingkreis]b, il comportamento è esattamente l'opposto: la resistenza *$Z$* è molto alta alla frequenza di risonanza, cfr. figura [ref:e_psk_frequenzgang]. Tuttavia, a frequenze superiori alla frequenza di risonanza, il condensatore presenta una bassa resistenza, per cui la resistenza di questo circuito risonante diminuisce. A frequenze inferiori alla frequenza di risonanza, invece, la bobina presenta una bassa resistenza, per cui anche a frequenze più basse la resistenza del circuito risonante diminuisce.
Nei circuiti risonanti paralleli, quindi, la resistenza è massima alla frequenza di risonanza. A frequenze lontane dalla frequenza di risonanza, è il componente con la resistenza minore a determinare l'impedenza del circuito risonante parallelo.

<margin>
[picture:1036:e_psk_frequenzgang:Risposta in frequenza qualitativa di un circuito risonante parallelo]
</margin>

[question:ED206]
[question:ED207]

A seconda di come i circuiti risonanti paralleli e in serie sono impiegati nel percorso del segnale, è possibile attenuare o filtrare determinate gamme di frequenza. Per questo vogliamo utilizzare nuovamente il nostro approccio del partitore di tensione.

---

Iniziamo con i circuiti per le *bande di blocco*. Esistono due possibilità per costruirle come partitore di tensione: primo, il *circuito trappola* (cfr. figura [ref:e_saugkreis]) e secondo, il *circuito trappola* (cfr. figura [ref:e_sperrkreis]). Nelle figure sono rappresentati rispettivamente la resistenza dipendente dalla frequenza e la tensione d’uscita. Utilizzando le nostre regole note per il partitore di tensione, queste relazioni possono essere derivate e comprese in modo del tutto analogico ai circuiti RC trattati in precedenza. Poiché i circuiti risonanti paralleli in risonanza presentano un’alta resistenza, questi possono essere ben utilizzati come circuito trappola in serie nel percorso del segnale. Oppure si utilizza la bassa resistenza di risonanza di un circuito risonante in serie in parallelo al percorso del segnale come circuito trappola. Spesso, però, anche qui vengono utilizzate entrambe le configurazioni in combinazione. Un'applicazione per le bande di blocco è, ad esempio, la soppressione di singole gamme di frequenza, per esempio quando una stazione radio FM vicina disturba la ricezione.

[question:ED204]
[question:ED214]
[question:ED215]

<margin>
[picture:1038:e_saugkreis:Andamenti qualitativi in frequenza di un circuito trappola]
[picture:1040:e_sperrkreis:Andamenti qualitativi in frequenza di un circuito trappola]
</margin>

---

La seconda categoria di *circuiti* che si possono sviluppare dai circuiti risonanti sono i *filtri passa-banda*. Anche qui ci sono due modi per costruirli come *partitore di tensione*: primo, il *circuito di derivazione* (cfr. figura [ref:e_leitkreis]) e secondo, il *filtro passa-banda* (cfr. figura [ref:e_bandpass]). Anche qui la derivazione avviene come al solito attraverso il comportamento di un partitore di tensione. Per un filtro passa-banda, i circuiti risonanti paralleli sono posti in parallelo al percorso del segnale, poiché per frequenze lontane dalla risonanza hanno una bassa *resistenza* e, per così dire, le «cortocircuitano». Un circuito risonante serie in serie nel percorso del segnale provoca un'ulteriore *attenuazione* lontano dalla risonanza, mentre alla *frequenza* desiderata ha una bassa resistenza.

[question:ED203]

<margin>
[picture:1039:e_leitkreis:Risposte in frequenza qualitative di un circuito di derivazione]
[picture:1041:e_bandpass:Risposte in frequenza qualitative di un filtro passa-banda]
</margin>

Un esempio applicativo ovvio per i filtri passa-banda è il loro utilizzo nei ricevitori, dove è necessaria una pre-filtrazione di determinate bande di frequenza. In questo caso si utilizza un filtro che lascia passare solo una banda di frequenza desiderata, mentre tutte le altre frequenze vengono attenuate. Tali filtri passa-banda si trovano quindi in quasi ogni ricevitore, spesso anche separatamente per ogni singola banda delle onde corte. Progettati per potenze corrispondentemente elevate, i filtri passa-banda sono utilizzati anche in funzionamento in trasmissione, ad esempio durante contest comuni o fieldday, per minimizzare le interferenze reciproche tra stazioni vicine.

Per costruire filtri passa-banda e blocca-banda, si possono quindi utilizzare sia circuiti oscillanti serie che parallelo. È cruciale considerare come si comportano i rispettivi circuiti oscillanti in condizioni di risonanza. In base al loro comportamento, questi possono essere inseriti in serie nel percorso del segnale o in parallelo ad esso – eventualmente anche combinati più volte tra loro.

Nei filtri si possono utilizzare solo determinati tipi di condensatori adatti.
I condensatori elettrolitici, ad esempio, non sono adatti per circuiti RF, poiché la loro capacità dipende fortemente dalla frequenza e, inoltre, presentano un'elevata resistenza interna alle alte frequenze. I condensatori a film, invece, non sono adatti perché, a causa delle loro avvolgimenti (autoinduttanza), diventano fortemente dipendenti dalla frequenza soprattutto a partire dalle onde corte e hanno un fattore di qualità scarso.
I condensatori ceramici, invece, hanno solo piccole perdite e la capacità dipende poco dalla frequenza e dalla temperatura. Inoltre, sono facilmente reperibili anche per tensioni elevate.
Sono adatti anche i condensatori costituiti da piastre e aria come isolante, che si incontrano più comunemente come condensatori variabili. Per alte tensioni, i condensatori variabili vengono utilizzati anche negli accordatori d'antenna.

[question:ED216]
