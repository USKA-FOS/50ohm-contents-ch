Un componente molto importante e frequentemente utilizzato nella tecnica radio e nell'elettronica è il condensatore. Come mostrato nella figura [ref:e_kondensator_aufbau], un condensatore è costituito essenzialmente da due superfici conduttrici (piastre, strati o elettrodi), separate da un isolante – il cosiddetto materiale dielettrico/isolante.


<margin>
[picture:922:e_kondensator_aufbau:Principio di struttura di un condensatore]
</margin>

Le dimensioni geometriche determinano una proprietà importante di un condensatore, ovvero la capacità di immagazzinare cariche. Questa capacità è chiamata capacità e per essa viene utilizzata la lettera di formula $C$. Maggiore è la capacità, più cariche elettriche $Q$ possono essere immagazzinate. Se la tensione applicata viene aumentata, vengono immagazzinate anche più cariche.

La seguente formula mostra la relazione.

$Q = C \cdot U $

Questa formula non si trova nella raccolta di formule e non è necessaria per l'esame.

<unit>
L'unità della carica $Q$ è $\unit{\ampere\second}$
</unit>

<unit>
L'unità della capacità $C$ è $\unit{\ampere\second\per\volt}$ o brevemente *farad* $\unit{\farad}$ in onore del naturalista inglese Michael Faraday (1791 - 1867). $\qty{1}{\farad}$ è la capacità di un condensatore in cui viene immagazzinata una carica di $\qty{1}{\ampere\second}$ a una tensione di $\qty{1}{\volt}$.
</unit>

[question:EA101]

Quando a un condensatore viene applicata una tensione, tra le piastre conduttrici si crea un campo elettrico $E$. Abbiamo già appreso questa relazione nel capitolo sul campo elettrico: maggiore è la tensione applicata e minore è la distanza tra le piastre, più forte è il campo elettrico. Matematicamente, questo può essere espresso da:

$E = \frac{U}{d}$

Per calcolare la capacità del condensatore dalle dimensioni, serve la seguente formula dalla raccolta di formule:

---

$C = \frac{\varepsilon_0 \cdot \varepsilon_r \cdot A}{d}$

Di seguito sono scomposte le singole grandezze della formula:

- $A$ è l'area opposta delle piastre conduttrici
- $d$ è la distanza tra le superfici
- $\varepsilon_0 = \qty{0,885e-11}{\ampere\second\per\volt\meter}$ è la costante dielettrica del vuoto, una costante naturale
- $\varepsilon_r$ (si legge: «Epsilon R») è una proprietà specifica dell'isolante (materiale dielettrico/isolante) chiamata costante dielettrica relativa, che dipende dal materiale utilizzato. La tabella [ref:e_Dielektrizitätszahl] con i valori dei materiali si trova anche nella raccolta di formule.

<margin>
| Materiale | $\varepsilon_r$  |
| aria (secca) | 1,00059 |
| PE solido (polietilene) | 2,29 |
| schiuma PE | 1,5 |
| PTFE (Teflon) | 2,0 |
[table:e_Dielektrizitätszahl:Costante dielettrica relativa $\varepsilon_r$ ]
</margin>

Con l'aiuto della formula si possono già risolvere una serie di domande d'esame. Si nota innanzitutto che la tensione $U$ non compare nella formula.

[question:EC205]

La capacità di un condensatore diminuisce se la distanza tra le piastre aumenta.

[question:EC204]
[question:EC203]

---

Consideriamo innanzitutto il condensatore nel caso della corrente continua. Nella figura [ref:e_stromkreis_kondensator] è mostrato un circuito per caricare un condensatore. Si assume che il condensatore $C$ sia inizialmente scarico, cioè non abbia ancora immagazzinato carica elettrica. Quando l'interruttore viene chiuso, il condensatore $C$ viene collegato tramite una resistenza $R$ a una sorgente di tensione continua (batteria).

A causa della tensione applicata, si crea un campo elettrico tra le piastre del condensatore. Questo campo provoca una ridistribuzione delle cariche: gli elettroni vengono spinti dal polo negativo della sorgente di tensione verso la piastra del condensatore collegata, formando così un eccesso di elettroni lì. Contemporaneamente, gli elettroni vengono sottratti dalla piastra opposta verso il polo positivo della sorgente di tensione, creando una carenza di elettroni lì. Sebbene non scorra corrente attraverso il materiale dielettrico/isolante, questa separazione di carica porta alla carica del condensatore.

<margin>
[picture:1015:e_stromkreis_kondensator:Circuito per caricare un condensatore]
</margin>

---

Ciò significa: all'inizio scorre una corrente elevata, limitata solo dalla resistenza $R$. Con il tempo, sempre più cariche vengono immagazzinate nel condensatore. Di conseguenza, la corrente diminuisce continuamente, mentre la tensione $U_C$ ai capi del condensatore aumenta, fino a quando questo è completamente carico. In questo stato, alla fine non scorre più corrente.

Tuttavia, questo processo non avviene istantaneamente, ma con un ritardo temporale. La tensione del condensatore aumenta secondo una cosiddetta funzione esponenziale, come mostrato nella figura [ref:e_ladekurve_c]. La durata di questo processo di carica dipende dalla resistenza in serie: maggiore è la resistenza, più lungo è il tempo necessario affinché il condensatore sia «completamente» carico. Con un oscilloscopio, come mostrato nella figura [ref:e_lade_entladespannung_mit_oszilloskop], che abbiamo già conosciuto, è possibile osservare e studiare chiaramente questo andamento temporale.

<margin>
[picture:185:e_ladekurve_c:Tensione di carica di un condensatore]
</margin>

<margin>
[photo:247:e_lade_entladespannung_mit_oszilloskop:Tensione di carica e scarica su un condensatore]  
</margin>
 
Durante il processo di scarica, la corrente scorre in direzione opposta a quella della corrente di carica e la tensione ai capi del condensatore diminuisce gradualmente.

[question:EC201]

Nel caso della corrente alternata e delle tensioni alternate, dobbiamo considerare un altro aspetto importante: un condensatore si comporta come una resistenza dipendente dalla frequenza. Questa può essere descritta dalla relazione

$|X_C| = \frac{1}{\omega\cdot C} = \frac{1}{2\pi\cdot f \cdot C}$

e viene chiamata reattanza capacitiva $X_C$ (cfr. raccolta di formule).

I dettagli fisici esatti li impareremo solo nella sezione [sec:kondensator_2]. Tuttavia, è già importante sapere ora che la resistenza di un condensatore è inversamente proporzionale alla frequenza: se si riduce la frequenza, la reattanza capacitiva $X_C$ aumenta. Se invece si aumenta la frequenza, la resistenza diminuisce di conseguenza.

[question:EC202]

---

Ora abbiamo già appreso alcune proprietà elettriche fondamentali di un condensatore, e di seguito vogliamo occuparci anche delle diverse forme costruttive. La figura [ref:e_kondensatorvarianten] mostra diverse varianti di condensatori.

<margin>
[photo:206:e_kondensatorvarianten:Varianti di condensatori]
</margin>

Come materiale dielettrico/isolante, cioè strato isolante, possono essere utilizzati materiali diversi:

1. Aria nel condensatore variabile ad aria o nel trimmer ad aria
2. Pellicola di plastica nel condensatore a pellicola avvolta
3. Ceramica per condensatori HF con alto fattore di qualità e per condensatori SMD
4. Ossido metallico nel condensatore elettrolitico.

A seconda della struttura, si distinguono inoltre:

* Condensatori fissi sotto forma di condensatori ceramici, condensatori a pellicola e condensatori elettrolitici
* Condensatori variabili sotto forma di condensatori variabili e condensatori trimmer

---

*Condensatori ad aria* e *condensatori ceramici*, come mostrato nella figura [ref:e_aufbau_keramik_c], vengono ad esempio utilizzati volentieri per filtri HF. Perché sia così, lo vedremo nella sezione [sec:schwingkreis_1].

<margin>
[picture:923:e_aufbau_keramik_c: Condensatore ceramico]
</margin>

*Condensatori elettrolitici* (abbreviati ELKO), come mostrato nella figura [ref:e_spannungsfestigkeit_elkos], contengono una sottile lamina di alluminio ruvida, immersa in un elettrolita (ad esempio borace). L'elettrolita provoca un'ossidazione chimica della superficie dell'alluminio. Lo strato di ossido che si forma è molto sottile e quindi la capacità aumenta notevolmente con dimensioni ridotte. Tuttavia, lo strato sottile ha solo una tenuta in tensione limitata, indicata sull'ELKO.
I condensatori elettrolitici possono essere utilizzati solo con tensione continua. La polarità deve quindi essere rispettata, altrimenti lo strato di ossido si degrada e quindi la tenuta in tensione diminuisce. Il condensatore viene distrutto. Tutti gli altri condensatori possono essere collegati anche a tensione alternata.
[question:EC207]

<margin>
[photo:198:e_spannungsfestigkeit_elkos:Condensatori elettrolitici con tenuta in tensione di 16 volt e 25 volt]
</margin>

Per i condensatori a pellicola avvolta, le materie plastiche vengono lavorate con procedimenti speciali in pellicole estremamente sottili, dotate di elettrodi e successivamente avvolte in un avvolgimento o stratificate da singoli strati e assemblate in un condensatore, come mostrato nella figura [ref:e_aufbau_wickel_c]. Oltre ai condensatori ceramici e ai condensatori elettrolitici, sono tra i tipi di condensatori più utilizzati.

<margin>
[picture:49:e_aufbau_wickel_c:Condensatore a pellicola avvolta]
</margin>

I condensatori variabili sono spesso utilizzati negli stadi finali e nelle reti di adattamento. In essi la capacità può essere regolata montando una parte delle piastre del condensatore su un asse isolato che ruota tra piastre fisse. In questo modo cambia l'area di sovrapposizione effettiva delle piastre e quindi la capacità, come mostrato nella figura [ref:e_drehkondensator]. I condensatori trimmer funzionano secondo un principio simile, ma non sono destinati a una regolazione regolare. Servono piuttosto per una taratura una tantum o occasionale dei circuiti, ad esempio durante la messa in servizio o la calibrazione.

[question:EC206]

<margin>
 [picture:840:e_drehkondensator:Struttura di un condensatore variabile]
</margin>

I simboli di circuito utilizzati per i diversi condensatori differiscono anche come mostrato nella figura [ref:e_kondensator_schaltzeichen].

<margin>
[picture:924:e_kondensator_schaltzeichen:Simboli di circuito di diversi tipi di condensatori]

Assegnazione dei simboli di circuito: 
a) Condensatore fisso 
b) Condensatore polarizzato/ condensatore elettrolitico (Elko)/ condensatore al tantalio
c) Condensatore variabile (Drehko) 
d) Condensatore trimmer per scopi di taratura
</margin>
