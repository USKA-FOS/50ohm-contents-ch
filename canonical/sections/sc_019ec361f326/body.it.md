Abbiamo già conosciuto le tre grandezze più importanti dell'elettrotecnica, ovvero la tensione elettrica, la corrente elettrica e la resistenza:
* Inizialmente abbiamo imparato che le cariche elettriche vengono separate nelle sorgenti di tensione e così si genera una tensione elettrica. La indichiamo con la lettera $U$ e la misuriamo in volt ($\unit{V}$).
* Poi abbiamo imparato che la tensione elettrica fa sì che in un circuito chiuso scorra una corrente elettrica, che indichiamo con la lettera $I$ e misuriamo in ampere ($\unit{A}$).
* E all'inizio di questo capitolo abbiamo infine imparato che i consumatori in un circuito esercitano una resistenza e quindi frenano il flusso di corrente. La resistenza la indichiamo con la lettera $R$ e la misuriamo in ohm ($\unit{\ohm}$).

%<margin>
%[p-h-o-t-o:147:ohmsches_gesetz_comic:Rappresentazione figurata delle relazioni della legge di Ohm]
%</margin>

[question:NA203]

---

Ma come sono collegate queste tre grandezze? Osserviamo un esempio nella figura [ref:n_ohmsches_gesetz_stromkreis_mit_batterie]. Abbiamo un circuito costituito da una batteria come sorgente di tensione e da una resistenza. Conosciamo la tensione e possiamo misurare la corrente. La batteria ha una tensione di $\qty{10}{\volt}$, e scorre una corrente di $\qty{1}{\milli\ampere}$.

<margin>
[picture:664:n_ohmsches_gesetz_stromkreis_mit_batterie:Circuito con batteria]
</margin>

Se si sostituisse la batteria da $\qty{10}{\volt}$ nell'esempio con una batteria da $\qty{20}{\volt}$, allora anche la corrente aumenterebbe da $\qty{1}{\milli\ampere}$ a $\qty{2}{\milli\ampere}$. Quindi, se si raddoppia la tensione, anche la corrente si raddoppia. Analogamente, la corrente si dimezzerebbe a $\qty{0,5}{\milli\ampere}$ se si dimezzasse la tensione a $\qty{5}{\volt}$.

Possiamo riconoscere uno schema: nel nostro esempio, la tensione $U$ in volt è sempre 10000 volte maggiore della corrente $I$ in ampere. O espresso matematicamente:

$\dfrac{U}{I} = \dfrac{\qty{10}{\volt}}{\qty{0,001}{\ampere}} = \dfrac{\qty{20}{\volt}}{\qty{0,002}{\ampere}} = \dfrac{\qty{5}{\volt}}{\qty{0,0005}{\ampere}} = 10000 \frac{\unit{\volt}}{\unit{\ampere}}$

---

Nel linguaggio tecnico questo si chiama proporzionalità: $U$ è proporzionale a $I$. Lasciando da parte le unità, il cosiddetto *fattore di proporzionalità* nel nostro esempio è 10000: se si moltiplica un valore per 10000, si ottiene l'altro valore.
%Questo comportamento può essere immaginato di nuovo con il ciclo dell'acqua: se la pompa pompa con più pressione, anche più acqua scorrerà attraverso il circuito.

<indepth>
Il *fattore di proporzionalità* è il rapporto numerico tra due grandezze che sono proporzionali tra loro.
</indepth>

Ma rimane una domanda. Da dove viene ora questo fattore di 10000? La risposta è semplice: è la nostra resistenza $R$! E se ora consideriamo anche le unità, si compone un quadro completo: l'unità ohm è infatti definita in modo che $\qty{1}{\ohm}$ sia lo stesso di $\qty{1}{\volt\per\ampere}$. Pertanto, invece di $\qty{10000}{\volt\per\ampere}$ possiamo semplicemente scrivere $\qty{10000}{\ohm}$! La nostra resistenza è quindi $\qty{10000}{\ohm}$ o in breve $\qty{10}{\kilo\ohm}$:

$\qty{10000}{\volt\per\ampere} = \qty{10000}{\ohm}$

%Ma sorge ancora la seguente domanda: perché nell'esempio scorre esattamente $\qty{1}{\milli\ampere}$, quando la tensione è di $\qty{10}{\volt}$? L'entità della corrente dipende dal valore della resistenza. Se la resistenza è grande, la corrente sarà piccola, se invece la resistenza è piccola, allora la corrente sarà grande.

Abbiamo imparato: il valore della resistenza può essere calcolato dalla tensione e dalla corrente. Esso è il *rapporto tra tensione e corrente*, o in altre parole: se si divide la tensione per la corrente, si ottiene il valore della resistenza.

---

Questa relazione può essere rappresentata dalla seguente formula, che viene chiamata *legge di Ohm*: 

$ R = \dfrac{U}{I} $

<person>
Il fisico tedesco *Georg Simon Ohm* scoprì nel 1826 la relazione tra la tensione elettrica, la corrente elettrica e la resistenza. In suo onore, la formula $ R = \frac{U}{I} $ viene chiamata legge di Ohm.
</person>

[question:NB505]

Tuttavia, se si conosce solo la resistenza e la tensione e si vuole calcolare la corrispondente corrente, allora si può usare la legge di Ohm come segue: 

$ I = \dfrac{U}{R} $

Nel caso in cui si conosca solo la resistenza e la corrente e si voglia calcolare la corrispondente tensione, esiste un'altra variante della formula: 

$ U = R\cdot I $

[question:NB504]

Non è necessario memorizzare queste formule. Si trovano anche nella raccolta di formule, che viene fornita come ausilio durante l'esame. Per i calcoli si può usare una calcolatrice durante l'esame.

[question:NB502]
[question:NB503]
[question:NB501]
