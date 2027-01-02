Un collegamento di due resistenze *in serie* viene spesso utilizzato come *partitore di tensione*. Consideriamo innanzitutto il *partitore di tensione non caricato*, come appare anche nei seguenti esercizi. In un partitore di tensione non caricato, le tensioni sono proporzionali alle resistenze. Ciò significa, ad esempio, che su una resistenza di valore elevato cade una tensione maggiore, mentre su una resistenza di valore basso si può misurare una tensione corrispondentemente minore.

<margin>
[picture:819:E 63. Spannungsteiler:Partitore di tensione]
</margin>

<indepth>
Un importante partitore di tensione si trova ad esempio alla *base* di un transistor in un circuito amplificatore.
Si parla quindi di partitore di tensione di base. Lo esamineremo più in dettaglio nel capitolo *amplificatore*.
</indepth>

Questa relazione può essere espressa con varie formule, che troviamo nella *raccolta di formule*.:

$\frac{U_{1}}{U_{2}} = \frac{R_{1}}{R_{2}}$

o

$\frac{U_{2}}{U_g} = \frac{R_{2}}{R_{1} + R_{2}}$

<danger>
Per un partitore di tensione caricato queste formule non sono valide. Domande al riguardo seguiranno nel capitolo [sec:spannungsteiler_2].
</danger>

Nelle domande seguenti il termine partitore di tensione non è menzionato direttamente, ma dalla formulazione: «Come si ripartisce la tensione su due resistenze collegate in serie ....» si dovrebbe riconoscere che si tratta di un partitore di tensione.

[question:ED101]

Non sono forniti valori di resistenza concreti, quindi il risultato deve essere espresso come formula generale.
Secondo la domanda, $R_1$ è 5 volte maggiore di $R_2$, quindi su di esso deve essere misurabile anche una tensione 5 volte maggiore, ovvero $R_1 = 5 \cdot R_2$

Questa relazione può essere data come formula.

$\frac{U_{1}}{U_{2}} = \frac{5 \cdot R_2}{R_2}$

Le $R_2$ si semplificano e si ottiene:

$\frac{U_{1}}{U_{2}} = \frac{5}{1}$

Dopo qualche trasformazione otteniamo il risultato:

$U_{1} = U_{2} \cdot \frac{5}{1}$

$U_{1} = 5 \cdot U_{2}$

[question:ED102]

In questa domanda vale la relazione inversa rispetto alla domanda ED 101. Secondo la domanda, $R_1$ è 6 volte minore di $R_2$, quindi su di esso deve essere misurabile anche una tensione 6 volte minore.

Questa relazione espressa in una formula è ora:

$\frac{U_{1}}{U_{2}} = \frac{1}{6}$
  
$U_{1} = U_{2} \cdot {\frac{1}{6}}$
  
$U_1 = \frac{U_2}{6}$

[question:ED103]

In questa domanda sono forniti valori di resistenza concreti, che servono a determinare il rapporto del partitore di tensione. $R_1$ sta a $R_2$ come $\qty{10}{\kilo\ohm}$ sta a $\qty{20}{\kilo\ohm}$, quindi $1$ a $2$. $U_2$ deve quindi essere il *doppio* di $U_1$. Ma è data la *tensione totale* $U_g$. Questa è applicata a una *resistenza totale* di $\qty{30}{\kilo\ohm}$ e quindi si ripartisce nel *rapporto* $30$ a $20$ (o $3$ a $2$) rispetto a $R_2$. Su $R_2$ deve quindi essere misurabile la tensione $2/3$ di $U_g$.

Naturalmente questo risultato può essere calcolato anche con la formula della raccolta di formule:

$\frac{U_{2}}{U_g} = \frac{R_{2}}{R_{1} + R_{2}}$

e poi ricavata rispetto a $U_2$:

$U_{2} = \frac{R_{2}}{R_{1} + R_{2}} \cdot U_g$
