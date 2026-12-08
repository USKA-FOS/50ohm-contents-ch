Le tensioni alternate sinusoidali cambiano continuamente il loro valore. Per poterle descrivere meglio, esaminiamo di seguito tre importanti parametri caratteristici:

1. $\hat{U}$: il valore di picco di una tensione alternata
2. $U_\text{SS}$: il valore picco-picco
3. $U_\text{eff}$: il valore efficace

<margin>
[picture:834:e_wechselspannung_kenngroessen:I tre parametri caratteristici di una tensione alternata]
</margin>

---

Il *valore di picco* di una tensione alternata $\hat{U}$ corrisponde all'ampiezza, che abbiamo già conosciuto nella sezione [sec:sinusschwingung] (cfr. figura [ref:e_wechselspannung_kenngroessen]). È importante, tra l'altro, per la tenuta in tensione dei condensatori. La figura [ref:e_spannungsfestigkeit_elkos] mostra due condensatori elettrolitici con terminali, sui quali è stampata la tenuta in tensione ammissibile. Il valore di picco della tensione applicata non deve superare questo valore limite, altrimenti si rischia la distruzione del condensatore. Spesso si scelgono componenti con una tenuta in tensione superiore a quella necessaria – sia per motivi di sicurezza che per prolungarne la durata di vita.

<margin>
[photo:198:e_spannungsfestigkeit_elkos:Condensatori elettrolitici con tenuta in tensione di 16 volt e 25 volt]
</margin>

Un altro parametro caratteristico è il *valore picco-picco*. Questa è la differenza tra la massima e la minima escursione. Per tensioni alternate sinusoidali vale:

$U_\text{SS} = 2\cdot \hat{U}$
 
[question:EB406]
[question:EB407]

Quando non è la tensione, ma la potenza dei dispositivi o il carico termico di componenti e conduttori ad essere in primo piano, il valore di picco non è utile. Per questo caso è stato definito il *valore efficace*. Il valore efficace di una tensione alternata corrisponde al valore di una tensione continua che riscalderebbe una resistenza ohmica altrettanto intensamente.

---

Per tensioni sinusoidali, il valore di picco o di cresta è circa 1,4 volte maggiore del valore efficace (vedi figura [ref:e_wechselspannung_kenngroessen]). Il calcolo esatto porta a una formula semplice:

$U_{eff} = \frac{\hat{U}}{\sqrt{2}}$

o

$\hat{U} = U_{eff} \cdot \sqrt{2}$

Se una tensione alternata è indicata solo con la lettera $U$ senza aggiunte, di solito si intende il valore efficace. L'esempio più noto è la nostra tensione di rete di $\qty{230}{\volt}$ – anche qui si tratta del valore efficace. La tensione di picco è significativamente più alta, precisamente:

$ \hat{U} = \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{325}{\volt}$

<indepth>
La derivazione esatta di questa formula avviene utilizzando il calcolo integrale e va oltre le conoscenze richieste per l'esame di radioamatore. Chi ha familiarità con il calcolo integrale ed è interessato può leggere la derivazione qui: [Wikipedia](https://de.wikipedia.org/wiki/Effektivwert)
</indepth>

[question:EB401]

Il valore per $U_\text{SS}$ risulta quindi, per la tensione di rete, il doppio del valore di picco:

$ U_\text{SS} = 2 \cdot \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{651}{\volt}$

[question:EB402]

Lo stesso principio vale anche per le due domande seguenti:

[question:EB403]
[question:EB404]

---

%DARC TODO inserire riferimento al capitolo sulla potenza:

Nella prossima domanda si chiede indirettamente il valore efficace della tensione. Se si sa che $\frac{1}{\sqrt{2}} \approx 0,7$, si possono leggere direttamente i due risultati.

<indepth>
È importante che sia la tensione continua $\qty{0,7}{\volt}$ che la tensione continua $\qty{-0,7}{\volt}$ portino allo stesso risultato. Questo perché con una tensione negativa cambia anche il segno della corrente, il che tuttavia porta alla stessa potenza – poiché vale
 
 $P = U \cdot I$
 
</indepth>

[question:EB405]

A proposito: tutto quanto scritto qui sulle tensioni alternate vale in modo analogo per le correnti alternate.
