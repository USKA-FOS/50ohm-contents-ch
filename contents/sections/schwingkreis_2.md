Nella raccolta di formule troviamo la seguente formula per il calcolo della frequenza di taglio dei circuiti RC, ad esempio di filtri passa-alto o passa-basso:

$f_g = \frac{1}{2 \pi \cdot R \cdot C}$

Con questa formula possiamo risolvere una serie di domande d'esame.

<indepth>
Per i lettori interessati alla matematica: la formula per la frequenza di taglio di un circuito RC può essere derivata anche considerando le impedenze complesse della resistenza e del condensatore. Consideriamo il filtro passa-basso RC come un partitore di tensione dipendente dalla frequenza.

[picture:175:a_rc_tiepass:Filtro passa-basso RC come partitore di tensione dipendente dalla frequenza]

Per il rapporto tra tensione d'uscita e tensione d'ingresso vale:

$\frac{|U_A|}{|U_E|} = \frac{|X_C|}{|R + X_C|}$

La reattanza capacitiva del condensatore è:

$X_C = \frac{1}{j\omega C}$

Da ciò risulta:

$\frac{|U_A|}{|U_E|} = \frac{\left|\frac{1}{j\omega C}\right|}{\left|R + \frac{1}{j\omega C}\right|}$

Per i moduli otteniamo:

$\frac{|U_A|}{|U_E|} = \frac{\frac{1}{\omega C}}{\sqrt{R^2 + \frac{1}{\omega^2 C^2}}}$

Moltiplicando numeratore e denominatore per $\omega C$, l'espressione si semplifica in:

$\frac{|U_A|}{|U_E|} = \frac{1}{\sqrt{1 + R^2\omega^2 C^2}}$

La frequenza di taglio è definita in modo che la tensione d'uscita sia scesa al fattore $\frac{1}{\sqrt{2}} \approx 0{,}707$ del valore originale. Ciò corrisponde a circa $\qty{70}{\percent}$ del valore originale, ovvero a un calo di livello di $\qty{3}{\dB}$.

$\frac{|U_A|}{|U_E|} = \frac{1}{\sqrt{2}}$

Da ciò segue:

$\frac{1}{\sqrt{1 + R^2\omega^2 C^2}} = \frac{1}{\sqrt{2}}$

Quindi deve valere:

$R^2\omega^2 C^2 = 1$

e quindi:

$\omega R C = 1$

Con $\omega = 2\pi f$ risulta:

$2\pi f_g R C = 1$

Da ciò segue per la frequenza di taglio:

$f_g = \frac{1}{2\pi R C}$
</indepth>

[question:AD201]
[question:AD202]
[question:AD203]

---

La risposta in ampiezza di un circuito oscillante serie composto da una resistenza, una bobina e un condensatore, come mostrato nella figura [ref:a_serienschwingkreis], si calcola con la seguente formula:

$Z = \sqrt{R^2+\left(X_\text{L} - X_\text{C}\right)^2}$

<margin>
[picture:181:a_serienschwingkreis:Circuito oscillante serie]
</margin>

---

Se la reattanza della bobina è uguale alla reattanza del condensatore, cioè $X_\text{L} = X_\text{C}$, allora per l'impedenza risulta:

$Z=\sqrt{R^2+\left(0\right)^2}=\sqrt{R^2}=R$

In questo caso si tratta della cosiddetta *frequenza di risonanza* $f_0$ del circuito oscillante, in cui l'impedenza è determinata solo dalla resistenza ohmica. A frequenze sopra e sotto la frequenza di risonanza, l'impedenza è maggiore della resistenza ohmica, poiché o la bobina o il condensatore hanno una reattanza più alta. La figura [ref:a_serienschwingkreis_frequenzgang] mostra la risposta in ampiezza di un circuito oscillante serie, in cui la frequenza di risonanza è chiaramente riconoscibile. A frequenze sopra e sotto la frequenza di risonanza, abbiamo quindi nel circuito oscillante serie una resistenza totale (impedenza) elevata. Ad alta frequenza la bobina ha un'alta resistenza. A bassa frequenza il condensatore ha un'alta resistenza.

<margin>
[picture:1037:a_serienschwingkreis_frequenzgang:Risposta in ampiezza di un circuito oscillante serie]
</margin>

[question:AD206]
[question:AD207]
[question:AD204]

Per i circuiti oscillanti parallelo e serie, in condizioni di risonanza, vale quindi la seguente relazione, come mostrato sopra:

$X_\text{C} = X_\text{L}$

Se ora sostituiamo le formule per le reattanze di bobina e condensatore nell'equazione sopra, otteniamo:

$2\pi f \cdot L = \frac{1}{2\pi f \cdot C}$

Così si ottiene la formula:

$f_0 = \frac{1}{2\pi \sqrt{L\cdot C}}$

---

Questa formula si chiama formula di Thomson e vale sia per i circuiti oscillanti parallelo che serie. Nella raccolta di formule la troviamo sotto il tema «circuiti oscillanti». Essa afferma che la frequenza di risonanza di un circuito oscillante dipende solo dall'induttanza della bobina e dalla capacità del condensatore. Le resistenze ohmiche e le perdite non hanno alcuna influenza sulla frequenza di risonanza. Con la formula possiamo calcolare la frequenza di risonanza dei circuiti oscillanti.

<indepth>
Le resistenze ohmiche nei circuiti oscillanti parallelo e serie influenzano però il fattore di qualità ($Q$) e quindi la larghezza di banda ($B$) del circuito oscillante - su questo torneremo più avanti in dettaglio.
</indepth>


[question:AD208]
[question:AD209]
[question:AD210]

---

La frequenza di risonanza dei circuiti oscillanti parallelo viene calcolata esattamente come per i circuiti oscillanti serie con la formula di Thomson menzionata prima.

[question:AD211]
[question:AD212]

---

Per modificare la frequenza di risonanza dei circuiti oscillanti, si può cambiare l'induttanza della bobina o la capacità del condensatore nel circuito oscillante.
Come si evince dalla formula di Thomson, le grandezze $L$ e $C$ si trovano ciascuna sotto la linea di frazione. Ciò fa sì che un aumento di $L$ o $C$ provochi una riduzione della frequenza del circuito oscillante, poiché il denominatore della formula diventa più grande. Con una diminuzione di $L$ o $C$ vale invece che la frequenza di risonanza del circuito oscillante aumenta.

<indepth>
La radice quadrata non ha alcuna influenza su questa relazione, poiché la radice di un numero più grande è anch'essa un numero più grande. La relazione qui non è però lineare.
</indepth>

L'induttanza di una bobina può essere aumentata aumentando il numero di spire, avvicinando le spire o introducendo un nucleo di ferrite.
Viceversa, l'induttanza di una bobina può essere ridotta diminuendo il numero di spire, allontanando le spire o rimuovendo un nucleo di ferrite o introducendo un nucleo di rame. La capacità dei condensatori può essere influenzata sostituendoli o utilizzando condensatori trimmer o variabili.

Con questa conoscenza possiamo ora rispondere alle seguenti domande.

[question:AD213]
[question:AD214]
[question:AD215]
[question:AD216]
[question:AD217]

Una combinazione di circuiti oscillanti parallelo e serie può, con un'opportuna disposizione, essere utilizzata come filtro passa-banda. In condizioni di risonanza, i circuiti oscillanti parallelo si comportano come resistenze di alto valore e il circuito oscillante serie come una resistenza di basso valore.

[question:AD205]

La larghezza di banda di filtri e passa-banda viene spesso indicata in relazione a un determinato valore di attenuazione. L'attenuazione descrive quanto un segnale viene attenuato rispetto al massimo passaggio.

Di solito la *larghezza di banda* di un filtro è definita tramite il cosiddetto punto a $\qty{-3}{\dB}$.

Al punto a $\qty{-3}{\dB}$ vale:

- Solo metà della potenza passa attraverso il filtro
- La tensione del segnale è ancora circa 0,7 volte il valore massimo

La larghezza di banda risulta dalla differenza tra la frequenza di taglio superiore e inferiore a $\qty{-3}{\dB}$:

$ B = f_\mathrm{o} - f_\mathrm{u} $

Dove:

- $f_\mathrm{o}$: frequenza di taglio superiore
- $f_\mathrm{u}$: frequenza di taglio inferiore

[question:AD220]

La larghezza di banda a $\qty{-3}{\dB}$ viene utilizzata per descrivere l'idoneità di un filtro per determinate modalità operative:

- Filtro a banda stretta con circa $\qty{500}{\hertz}$ di larghezza di banda: adatto per CW (telegrafia)
- Filtro a banda più larga con circa $\qty{2,7}{\kilo\hertz}$ di larghezza di banda: adatto per trasmissione vocale SSB

[question:AD221]
[question:AD222]

Nella domanda seguente non bisogna leggere il punto a $\qty{-3}{\dB}$, ma la larghezza di banda al punto a $\qty{-60}{\dB}$.

[question:AD219]

Il fattore di qualità di un circuito oscillante (in inglese Q-factor) è determinato dal rapporto tra le reattanze di capacità e induttanza in condizioni di risonanza e la resistenza di perdita ohmica. Se un circuito oscillante non contenesse alcuna resistenza di perdita ohmica, il suo fattore Q sarebbe infinito. I componenti reali hanno però sempre delle perdite. Le induttanze hanno sempre una resistenza di perdita ohmica, i condensatori hanno perdite dielettriche, che si manifestano anch'esse come resistenza ohmica. Più grandi sono le resistenze ohmiche in un circuito oscillante, minore sarà il suo fattore Q. Per filtri con alta selettività e pendenza ripida vengono spesso utilizzati filtri a quarzo.

Per il calcolo del fattore Q utilizziamo le corrispondenti formule dalla raccolta di formule, a seconda che si tratti di un circuito oscillante parallelo o serie:

Per il circuito oscillante serie vale in condizioni di risonanza ($X_\text{L} = X_\text{C}$):

$Q = \frac{f_0}{B} = \frac{X_\text{L}}{R_\text{S}}$

Per il circuito oscillante parallelo vale in condizioni di risonanza ($X_\text{L} = X_\text{C}$):

$Q = \frac{f_0}{B} = \frac{R_\text{P}}{X_\text{L}}$

[question:AD225]


---

In base all'esempio di calcolo sopra, possiamo ora calcolare anche il fattore di qualità del circuito oscillante parallelo. La frequenza di risonanza viene calcolata come nell'esempio precedente. Bisogna però notare che per il calcolo di $Q$ va usata la formula per il circuito oscillante parallelo:

$Q = \frac{f_0}{B} = \frac{R_\text{P}}{X_\text{L}}$

[question:AD226]

La larghezza di banda dei circuiti oscillanti parallelo e serie può ora essere calcolata altrettanto semplicemente dalla frequenza di risonanza del circuito oscillante e dal suo fattore di qualità come segue (formula per questo nella raccolta di formule):

$Q = \frac{f_0}{B}$

Riorganizzando la formula si ottiene la larghezza di banda $B$:

$B = \frac{f_0}{Q}$

La formula suddetta vale sia per il circuito oscillante serie che parallelo!

[question:AD224]

Di conseguenza, con la conoscenza descritta in precedenza, si può ora calcolare passo dopo passo anche la seguente domanda.
[question:AD223]

---

Per la trasmissione di segnali tra stadi di circuito e nei filtri di trasmettitori e ricevitori vengono spesso utilizzati circuiti oscillanti accoppiati. In questo caso due circuiti oscillanti sono accoppiati induttivamente o capacitivamente. La figura [ref:a_gekoppelte_schwingkreise] mostra un accoppiamento induttivo. Questo accoppiamento può, a seconda dell'applicazione, essere

- *lasco* (d),
- *sottocritico* (c),
- *critico* (b) o
- *sopracritico* (a).

Il grado di accoppiamento determina l'influenza reciproca e quindi la larghezza di banda e la curva di trasmissione dell'intera disposizione.

<margin>
[picture:184:a_gekoppelte_schwingkreise:Accoppiamento di circuiti oscillanti]
</margin>

Con accoppiamento lasco e sottocritico c'è poca influenza reciproca; per questo l'attenuazione d'inserzione della disposizione è relativamente alta e la larghezza di banda relativamente bassa.

Con accoppiamento critico i due circuiti oscillanti si influenzano a vicenda proprio in modo che si formi una curva di trasmissione piatta nell'intervallo di passaggio con bassa attenuazione e che questa sia completamente piatta nell'intervallo di passaggio desiderato (plateau). La larghezza di banda della disposizione è qui maggiore che con accoppiamento lasco e sottocritico. Da questo si riconosce bene un accoppiamento critico.

Con accoppiamento sopracritico l'influenza reciproca dei due circuiti oscillanti è molto forte, il che porta a una forte variazione di entrambe le frequenze di risonanza e quindi a una grande larghezza di banda. Ciò distorce fortemente la curva di trasmissione nell'intervallo di passaggio e si formano due punti di risonanza a sinistra e a destra della frequenza centrale. La curva di trasmissione presenta un «avvallamento». Da questo si riconosce bene l'accoppiamento sopracritico.

[question:AD227]
[question:AD228]
[question:AD229]