Spesso ci troviamo di fronte al problema che un valore di resistenza desiderato non è contenuto nella cosiddetta «serie normalizzata delle resistenze». Potrebbe anche succedere che una resistenza debba dissipare una grande potenza, cosa non possibile con le resistenze singole disponibili in commercio — per citare solo due esempi. Ora esamineremo come possiamo ottenere altri valori di resistenza collegando le resistenze in serie o in parallelo.

Dalla legge di Ohm possiamo derivare le regole per i collegamenti in serie e in parallelo delle resistenze:

$U=R \cdot I$

<margin>
[picture:819:e_spannungsteiler:Partitore di tensione]
</margin>

La figura [ref:e_spannungsteiler] mostra due resistenze $R_1$ e $R_2$, collegate una dopo l'altra. Sono attraversate dalla stessa corrente *I*. Ai capi delle resistenze cadono quindi le tensioni

$U_1 = R_1 \cdot I$ e  $U_2 = R_2 \cdot I$.
La tensione totale $U_g$ è semplicemente la somma di queste due tensioni:

$U_g = U_1 + U_2 = R_{\mathrm{ges}} \cdot {I} = R_1 \cdot I + R_2 \cdot I$

Ora possiamo calcolare la resistenza che si vede tra i terminali esterni:
$R_{\mathrm{ges}} = \frac{U_g}{I} = R_1 + R_2$, perché su entrambi i lati dell'equazione la corrente $I$ si semplifica.

Il tutto funziona anche con più di due resistenze, come mostrato nella raccolta di formule:

$R_{\mathrm{ges}} = R_1 + R_2 + R_3 + R_4 + \dots$

---

Ma come si comporta se colleghiamo due resistenze $R_1$ e $R_2$ in parallelo come mostrato nella figura [ref:e_parallelschaltung]?

Ora ai capi di entrambe le resistenze è applicata la stessa tensione $U$, che fa scorrere nelle resistenze le correnti

$I_1 = \frac{U}{R_1}$ e $I_2 = \frac{U}{R_2}$.

<margin>
[picture:945:e_parallelschaltung:In questo circuito sono visibili tutte le tensioni e le correnti.]
</margin>

La corrente che scorre nel circuito esterno è la somma di queste due correnti:

$I = I_1 + I_2 = \frac{U}{R_1} + \frac{U}{R_2}$

Cerchiamo ancora una resistenza totale $R_{\mathrm{ges}}$, per la quale deve allora valere: $I=\frac{U}{R_{\mathrm{ges}}}$ e quindi:

$\dfrac{1}{R_{\mathrm{ges}}} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$

---

Il reciproco della resistenza totale è quindi la somma dei reciproci delle singole resistenze. Una conseguenza è che in un collegamento in parallelo di una serie di resistenze uguali, si divide semplicemente il valore della singola resistenza per il numero di resistenze.

Anche qui possiamo eseguire il calcolo per un numero qualsiasi di resistenze in parallelo (cfr. raccolta di formule):

$\dfrac{1}{R_{\mathrm{ges}}} = \dfrac{1}{R_1} + \dfrac{1}{R_2} + \dfrac{1}{R_3} + \dfrac{1}{R_4} + \dots$

L'espressione per due resistenze in parallelo possiamo anche scriverla, secondo le regole del calcolo frazionario, come:

$R_{\mathrm{ges}} = \dfrac{R_1 \cdot R_2}{R_1 + R_2}$

<tip>
Nel collegamento in serie, il valore della resistenza totale è sempre maggiore della più grande singola resistenza. Nel collegamento in parallelo, la resistenza totale è sempre minore della più piccola singola resistenza.
</tip>

---

[question:ED104]
[question:ED105]
[question:ED106]

<tip>
Prestare molta attenzione che le resistenze utilizzate nel calcolo abbiano sempre le stesse unità di misura. Raccomandiamo sempre di passare, se possibile, all'unità base ($\unit{\ohm}$). Se colleghiamo ad esempio una resistenza da $\qty{1}{\kilo\ohm}$ e una da $\qty{10}{\ohm}$ in serie, allora calcoliamo $\qty{1000}{\ohm} + \qty{10}{\ohm} = \qty{1010}{\ohm}$.
</tip>

---

Alcuni degli esercizi contengono reti di resistenze in cui sono presenti sia un collegamento in serie che uno in parallelo. In tal caso procediamo così, ad esempio convertendo prima il collegamento in parallelo in una resistenza equivalente, che poi sommiamo con la terza resistenza collegata in serie. Oppure viceversa, a seconda di ciò che suggerisce lo schema elettrico.

<tip>
[picture:305:e_tipp_aufgabe:Circuito di esempio]

Un importante metodo di soluzione è il «metodo dell'osservazione attenta» ... ad esempio c'è un circuito che ha una resistenza $R_1$ in serie con due resistenze $R_2$ e $R_3$ collegate in parallelo. I valori sono $R_1 = \qty{1}{\kilo\ohm}$, $R_2 = \qty{2000}{\ohm}$ e $R_3 = \qty{2}{\kilo\ohm}$. Ma ora $\qty{2}{\kilo\ohm} = \qty{2000}{\ohm}$. Il collegamento in parallelo di $R_2$ e $R_3$ dà una resistenza che è grande la metà: $\qty{1000}{\ohm} = \qty{1}{\kilo\ohm}$. La colleghiamo in serie con $R_1$ e otteniamo il risultato: $R_{\mathrm{ges}} = \qty{2}{\kilo\ohm}$.
</tip>

[question:ED111]
[question:ED110]
[question:ED112]
[question:ED113]
[question:ED108]
[question:ED109]

Nelle considerazioni sulla potenza, è meglio partire dall'espressione nota per la potenza:

$P = U \cdot I$

Nel collegamento in serie di, ad esempio, tre resistenze uguali, attraverso tutte le resistenze scorre la stessa corrente, ma su ogni singola resistenza cade solo un terzo della tensione esterna. Nel collegamento in parallelo, su tutte le resistenze è applicata la stessa tensione, ma la corrente si divide su tre percorsi. In entrambi i casi, quindi, il circuito sopporta il triplo della potenza della singola resistenza.

[question:ED107]
