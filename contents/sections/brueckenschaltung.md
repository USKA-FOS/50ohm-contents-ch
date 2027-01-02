Il circuito a ponte è una disposizione di quattro resistenze, utilizzata tra l'altro per la misurazione precisa delle resistenze. Un esempio pratico noto è il ponte di Wheatstone. Il circuito è costituito da due partitori di tensione collegati in parallelo. Tra i punti centrali dei due partitori di tensione si trova il cosiddetto ramo del ponte, dove può essere misurata la tensione di ponte $U_\mathrm{AB}$.

<margin>
[picture:343:a_Brückenschaltung:Circuito a ponte tipico con 4 resistenze]
</margin>

Particolarmente interessante è il caso del ponte bilanciato. Questo si verifica quando i rapporti dei partitori di tensione su entrambi i lati sono uguali. Allora i due punti centrali hanno lo stesso potenziale elettrico e non scorre corrente attraverso il ramo del ponte o lo strumento di misura collegato.

Le singole resistenze non devono necessariamente avere lo stesso valore. È decisivo solo che il rapporto delle resistenze su entrambi i lati coincida.

Per lo stato bilanciato vale quindi:

$ U_\mathrm{AB} = \qty{0}{\volt} $

e quindi:

$ \frac{R_1}{R_2} = \frac{R_3}{R_4} $

Il ponte di Wheatstone è quindi particolarmente adatto per determinare resistenze sconosciute o piccole variazioni di resistenza. Come funzioni esattamente è descritto nell'approfondimento seguente.

<indepth>
Il caso speciale in cui i rapporti dei partitori di tensione nel circuito a ponte a sinistra e a destra sono uguali viene applicato per misurare resistenze sconosciute. Charles Wheatstone (fisico britannico) rese noto il circuito a ponte per la misurazione di resistenze sconosciute nel 1843.

Durante la misurazione, una resistenza di precisione regolabile viene modificata finché lo strumento di misura sensibile nel ramo del ponte non indica più alcun flusso di corrente. Allora il ponte è bilanciato e si può determinare il valore della resistenza sconosciuta utilizzando la scala e il moltiplicatore di portata.

Un esempio si vede nella figura [ref:a_pontavi]. Qui c'è un moltiplicatore che può assumere valori di 0,1/1/10/100. Per la regolazione fine c'è la grande manopola rotante.
[photo:286:a_pontavi:Ponte di misura per resistenze secondo Wheatstone (Pontavi)]

La figura [ref:a_pontavi_schaltung] mostra lo schema elettrico semplificato di questo strumento di misura. Al punto $X$ viene collegata la resistenza sconosciuta. Inizialmente si imposta con il moltiplicatore l'ordine di grandezza stimato della resistenza sconosciuta. Poi si modifica con la grande manopola rotante la resistenza di precisione finché il ponte non è bilanciato. Lo strumento di misura indica quindi che non scorre più corrente attraverso il ramo del ponte.

[picture:1076:a_pontavi_schaltung:Schema elettrico ponte di misura per resistenze (Pontavi)]
</indepth>

[question:AD111]

Poiché nel seguente esercizio tutte le resistenze hanno lo stesso valore, anche i rapporti dei partitori di tensione devono essere uguali. Questo corrisponde al caso speciale descritto.

[question:AD112]

Nella domanda seguente il caso speciale non si verifica, poiché i rapporti dei partitori di tensione sono diversi. Sebbene ci siano resistenze simili, sono scambiate se osservate dall'alto verso il basso. L'esercizio può essere risolto con la conoscenza del partitore di tensione non caricato.

[question:AD113]

Sul lato sinistro troviamo il rapporto $\qty{1}{\kilo\ohm}$ a $\qty{10}{\kilo\ohm} = 1/10$.
Supponendo che lo strumento di misura sia ad altissima impedenza o scollegato, misuriamo sul lato sinistro, con una tensione di servizio di $\qty{11}{\volt}$, sulla resistenza superiore ($R_1$) esattamente $\qty{1}{\volt}$ e su quella inferiore ($R_2$) $\qty{10}{\volt}$. Il potenziale nel punto di misura A è quindi $\qty{10}{\volt}$ misurato rispetto a massa.

Sul lato destro troviamo il rapporto $\qty{10}{\kilo\ohm}$ a $\qty{1}{\kilo\ohm} = 10/1$ e quindi misuriamo $\qty{10}{\volt}$ sulla resistenza superiore ($R_3$) e $\qty{1}{\volt}$ su quella inferiore ($R_4$). Il potenziale nel punto di misura B è quindi $\qty{1}{\volt}$ misurato rispetto a massa.

La differenza di potenziale tra A e B è quindi di $\qty{9}{\volt}$, con il punto di misura A di $\qty{9}{\volt}$ più positivo del punto di misura B.
