Abbiamo già conosciuto alcune forme di antenna. Ora vogliamo discutere più in dettaglio le proprietà delle diverse antenne. I dipoli alimentati al centro sono *antenne simmetriche*. Per antenna simmetrica intendiamo un'antenna che, idealmente, in funzionamento presenta su entrambi i poli (ad esempio i punti di alimentazione di ogni braccio di un dipolo) la stessa tensione rispetto a terra, a parte il segno. Questo è il caso dei dipoli, inclusi i dipoli ripiegati e anche le antenne Yagi-Uda basate su di essi. Un'antenna Groundplane, invece, idealmente presenta al punto di connessione dei radiali il potenziale di terra (cioè una tensione di zero rispetto alla terra) e quindi non rientra tra le antenne simmetriche.

<indepth>
Anche per i cavi di trasmissione del segnale, ad esempio la linea di alimentazione di un'antenna, si distingue tra *cavi simmetrici e asimmetrici*. Anche qui la simmetria si riferisce alle tensioni elettriche, idealmente prevalenti, rispetto a terra. In un cavo coassiale le correnti dovrebbero essere simmetriche, ma solo il conduttore interno dovrebbe avere tensione rispetto a terra. I cavi coassiali appartengono quindi alle linee di alimentazione asimmetriche. Come impareremo più avanti, queste linee di alimentazione asimmetriche dovrebbero essere collegate a un'antenna simmetrica solo tramite un cosiddetto simmetrizzatore (balun).
</indepth>

[question:EG213]

---

Una forma costruttiva di antenna popolare è un filo lungo complessivamente circa una lunghezza d’onda a forma di cerchio, quadrato, triangolo o simile. Si parla allora delle cosiddette antenne a *loop* a onda intera. Molto popolare per la sua semplice struttura è la cosiddetta antenna Delta-Loop, che, come la grande Delta (Δ) dell'alfabeto greco, ha la forma di un triangolo.

<margin>
[picture:311:e_delta_loop:Esempio di antenna Delta-Loop]
</margin>

[question:EG101]

<indepth>
La *forma* esatta non è cruciale per le antenne a loop a onda intera, purché la lunghezza del filo corrisponda circa a una lunghezza d’onda. A seconda della forma, tuttavia, possono risultare impedenze di alimentazione diverse o guadagni d'antenna leggermente migliori o peggiori.
</indepth>

---

Dalle antenne a loop a onda intera vanno distinte le cosiddette *antenne magnetiche a loop* (Magnetic-Loop), che hanno dimensioni molto più piccole rispetto alla lunghezza d’onda e generano un campo magnetico vicino (cfr. figura [ref:e_mag_loop]).

<margin>
[picture:977:e_mag_loop:Esempio di antenna Magnetic-Loop]
</margin>

[question:EG105]

<indepth>
Sebbene tali antenne magnetiche a loop siano fondamentalmente adatte anche per il funzionamento in trasmissione, è difficile ottenere un alto *rendimento*. Rendimenti tra $\qty{1}{\percent}$ e $\qty{10}{\percent}$ sono comuni per le antenne magnetiche in trasmissione. Tuttavia, queste Magnetic-Loop possono offrire vantaggi rispetto ad altre antenne: oltre alla struttura compatta, spesso risentono meno di oggetti conduttivi o attenuanti presenti nel campo vicino, ad esempio muri o tegole del tetto se montate all'interno o sotto un tetto.
</indepth>

---

Le *antenne alimentate all'estremità* sono alimentate da un'estremità. Di solito la loro lunghezza è di mezza lunghezza d’onda. Si parla allora anche di dipolo a semionda alimentato all'estremità (in inglese: end fed half wave, EFHW). Tale antenna richiede una tensione significativamente più alta rispetto alla corrente, che può essere generata da un adattatore appropriato, ad esempio un circuito Fuchs. I dipoli a semionda alimentati all'estremità, adattati con un circuito Fuchs, sono di conseguenza chiamati antenne Fuchs.

[question:EG104]
[question:EG103]

<margin>
[picture:310:e_fuchsantenne:Esempio di antenna Fuchs]
</margin>

<person>
Il circuito Fuchs, o rispettivamente l'antenna Fuchs, prende il nome da *Dr. Josef Fuchs* (nominativo radioamatoriale OE1JF, UO1JF e EAAA), che la fece anche brevettare nel 1927.
</person>

<indepth>
Anche un'antenna alimentata all'estremità richiede un *contrappeso*, ad esempio sotto forma di un filo di $\lambda / 4$ o di un'altra forma di messa a terra in RF. Tuttavia, le correnti che si presentano al punto di alimentazione negli EFHW sono significativamente più piccole, motivo per cui può essere sufficiente anche una messa a terra meno buona, ad esempio un'estremità di filo corta di solo un decimo o addirittura un ventesimo della lunghezza d’onda. A volte fungono da terra solo lo schermo della linea di alimentazione o altri elementi metallici (in realtà destinati ad altri scopi).
  
Da non confondere con i dipoli a semionda alimentati all'estremità sono le *antenne a filo lungo* alimentate all'estremità, in cui la lunghezza è nettamente superiore a una lunghezza d’onda. La confusione deriva dal fatto che i dipoli a semionda alimentati all'estremità sono spesso utilizzati anche su frequenze più alte, per le quali rappresentano di fatto un'antenna a filo lungo.
</indepth>

---

La direttività di un'antenna può essere rappresentata in un cosiddetto diagramma di radiazione. Qui, per un piano, in ogni direzione viene riportato il guadagno, rispettivamente l'intensità di campo o la potenza irradiata. Più l'andamento del grafico è lontano dal centro, maggiore è il guadagno, rispettivamente più alta è l'intensità di campo e la potenza irradiata nel campo lontano. Se non viene utilizzata una scala con angoli, spesso si rappresenta anche la disposizione meccanica dell'antenna nello stesso diagramma, per chiarire quale direzione nel diagramma corrisponde a quale direzione rispetto alla disposizione dell'antenna.

Un dipolo non irradia, come si potrebbe erroneamente supporre, nella direzione del filo, ma perpendicolarmente ad esso. Considerato in un piano e rappresentato come diagramma di radiazione, si ottengono corrispondenti lobi (ad esempio a sinistra e a destra) accanto al dipolo (cfr. figura [ref:e_dipol_strahlungsdiagramm]). Un dipolo sospeso verticalmente irradia quindi, ad esempio, a sinistra e a destra e in avanti e indietro. Poiché il diagramma di radiazione considera solo un piano, si vede ad esempio solo un lobo per l'irradiazione a sinistra e un lobo per l'irradiazione a destra. A seconda della scala, questi lobi possono apparire circolari.

<margin>
[picture:1045:e_dipol_strahlungsdiagramm:Esempio dell'irradiazione del dipolo]
</margin>

<indepth>
Un *lobo circolare* in sezione si ottiene con una scala lineare rispetto all'intensità di campo, quando si considera un dipolo fortemente accorciato (dipolo hertziano). Un dipolo a semionda ha in realtà un guadagno leggermente più alto corrispondente a un lobo leggermente più stretto. Tuttavia, nelle domande d'esame troviamo una rappresentazione circolare, che è corretta solo approssimativamente. Con una scala lineare rispetto alla potenza irradiata nella rispettiva direzione, il lobo dovrebbe essere ancora più stretto.
</indepth>

[question:EG215]
[question:EG214]

---

A causa della caratteristica di irradiazione perpendicolare al dipolo, un dipolo a semionda montato verticalmente può consentire un'irradiazione piatta, che può essere desiderabile, ad esempio, nel funzionamento DX ma anche nei contatti tramite onda diretta o di terra.

[question:EG219]

<margin>
[photo:316:e_vertikaldipol:Dipolo verticale $\frac{\lambda}{2}$]
</margin>

---

Un caso speciale di antenna verticale è l'antenna $\frac{5}{8}\lambda$ eccitata contro terra (o contro la carrozzeria di un veicolo) (cfr. figura [ref:e_fuenf_achtel]). Qui la lunghezza è scelta per un motivo specifico, pari a $\qty{0.625}{\lambda}$. Il radiatore è quindi meccanicamente circa 2,5 volte più lungo di quello di una normale Groundplane $\frac{\lambda}{4}$ ($\qty{0.25}{\lambda}$). La maggiore lunghezza del radiatore modifica vantaggiosamente il diagramma di radiazione verticale, come mostrato in figura [ref:a_5_8_lambda_strahlung]: più potenza irradiata viene concentrata verso l'orizzonte, meno viene irradiata verso l'alto o il basso. Ciò comporta generalmente, per collegamenti terrestri a parità di potenza, una portata maggiore. Una lunghezza del radiatore di circa $\frac{5}{8} \lambda$ è ottimale per questo effetto: se il radiatore viene ulteriormente allungato, si perde di nuovo più potenza verso l'alto e il basso.

[question:EG108]

<margin>
[picture:1134:a_5_8_lambda_strahlung:Diagramma di radiazione e distribuzione di corrente di antenne verticali con terra ideale]
[picture:650:e_fuenf_achtel:Antenna $5/8 \lambda$]
</margin>

---

Anche un'antenna Groundplane irradia perpendicolarmente al radiatore (non ai radiali). Poiché il diagramma di radiazione spesso considera l'antenna Groundplane dall'alto, risulta quasi un'antenna omnidirezionale, che presenta quasi lo stesso guadagno in tutte le direzioni cardinali (cfr. figura [ref:e_ground_plane_abstrahlung]). I radiali hanno solo un'influenza minima e possono «deformare» leggermente il diagramma di radiazione, il che corrisponde a un guadagno leggermente diverso in determinate direzioni.

<margin>
[picture:1046:e_ground_plane_abstrahlung:Irradiazione antenna Groundplane]
</margin>

[question:EG216]

<indepth>
Anche se il diagramma di radiazione di un'antenna Groundplane con radiali è leggermente *«deformato»*, questa deviazione in teoria è molto più piccola di quanto spesso rappresentato. Pertanto, un'antenna Groundplane è effettivamente un'antenna omnidirezionale quasi ideale nel piano.
</indepth>

---

Le antenne direzionali (ad esempio l'antenna Yagi-Uda) si caratterizzano per il fatto che il guadagno in una direzione è significativamente più alto che in altre direzioni, come mostrato in figura [ref:e_richtantenne_abstrahlung].

[question:EG217]

<margin>
[picture:1047:e_richtantenne_abstrahlung:Irradiazione antenna direzionale]
</margin>

---

A frequenze più elevate, ad esempio nella gamma UHF o oltre, vengono utilizzati anche antenne a tromba o antenne paraboliche (cfr. [ref:e_parabolantenne]). Allo stesso modo, su circuiti stampati di dispositivi più piccoli si trovano antenne a patch. Tutte queste forme costruttive di antenna sono insolite per la gamma delle onde corte, poiché raggiungerebbero dimensioni ingombranti. Pertanto, per le seguenti domande rimangono solo antenna a filo lungo, antenna Yagi-Uda, antenna a dipolo, antenna Windom, antenna Delta-Loop.

[question:EG106]

<margin>
[picture:850:e_parabolantenne:Antenna parabolica]
</margin>

L'antenna a manicotto consiste in un manicotto lungo $\lambda / 4$ che funge da simmetrizzatore, rispettivamente induttanza di modo comune. Con questa conoscenza si può rispondere alla seguente domanda, poiché sia un manicotto che un'antenna Yagi-Uda incrociata, così come uno specchio parabolico, sarebbero ingombranti nella banda degli $\qty{80}{\meter}$.

[question:EG107]
