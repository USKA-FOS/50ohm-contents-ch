Noi esseri umani siamo abituati a utilizzare le dieci cifre da $\num{0}$ a $\num{9}$. Si parla di sistema decimale.

Per i computer, invece, è più semplice lavorare con solo $\num{2}$ cifre: lo $\num{0}$ e l'$\num{1}$. Ciò corrisponde a due stati: ad esempio spento e acceso, «transistor interdetto» e «transistor in conduzione» o anche $\qty{0}{\volt}$ e $\qty{5}{\volt}$. Ne risulta un sistema numerico binario o sistema duale.

[question:EA201]

Il conteggio funziona allo stesso modo in tutti i sistemi numerici (vedi tabella [ref:binaer_zahlensysteme]): si inizia da $\num{0}$ e si incrementano le cifre. Quando l'insieme di cifre disponibili termina, si ricomincia da capo e si scrive un $\num{1}$ davanti a ogni numero. Ecco perché nel sistema decimale dopo il $\num{9}$ viene il $\num{10}$. La cifra più a destra ha il valore che essa stessa rappresenta. Questo si chiama valore posizionale $\num{1}$.

---

Nel sistema decimale, la seconda cifra da destra vale dieci volte il suo valore nominale, quindi ha il valore posizionale $\num{10}$. Ogni posizione più a sinistra vale dieci volte quella immediatamente alla sua destra. Ad esempio, il numero decimale $\num{5573}$ della tabella [ref:binaer_stellenwert_dezimal] significa in realtà $5 \cdot 1000 + 5 \cdot 100 + 7 \cdot 10 + 3 \cdot 1$.

<margin>
|c: |c: |c: |c: |
|$\num{1000}$ | $\num{100}$ | $\num{10}$ | $\num{1}$ |
| $\num{5}$ | $\num{5}$ | $\num{7}$ | $\num{3}$ |
[table:binaer_stellenwert_dezimal:Valori posizionali del numero decimale a quattro cifre $\num{5573}$]

|r: Decimale | r: Duale |
| $\num{0}$ | $\num{0}$ |
| $\num{1}$ | $\num{1}$ |
| $\num{2}$ | $\num{10}$ |
| $\num{3}$ | $\num{11}$ |
| $\num{4}$ | $\num{100}$ |
| $\num{5}$ | $\num{101}$ |
| $\num{6}$ | $\num{110}$ |
| $\num{7}$ | $\num{111}$ |
| $\num{8}$ | $\num{1000}$ |
| $\num{9}$ | $\num{1001}$ |
| $\num{10}$ | $\num{1010}$ |
| $\num{11}$ | $\num{1011}$ |
| $\num{12}$ | $\num{1100}$ |
| $\num{13}$ | $\num{1101}$ |
| $\num{14}$ | $\num{1110}$ |
| $\num{15}$ | $\num{1111}$ |
[table:binaer_zahlensysteme:Numeri nel sistema decimale e in quello binario]
</margin>

Nel sistema binario ci sono solo due cifre, cioè $\num{0}$ e $\num{1}$. Come si vede nella tabella [ref:binar_stellenwert_dual], la prima posizione da destra ha il valore posizionale $\num{1}$, la seconda $\num{2}$, la terza $\num{4}$, la quarta $\num{8}$ e così via. I valori posizionali raddoppiano, invece di decuplicarsi, perché ci sono solo due cifre e non dieci. Una posizione nel sistema binario si chiama anche bit ($\unit{\bit}$).

|c: |c: |c: |c: |c: |c: |c: |c: |
| $\num{128}$ | $\num{64}$ | $\num{32}$ | $\num{16}$ | $\num{8}$ | $\num{4}$ | $\num{2}$ | $\num{1}$ |
| $\num{1}$ | $\num{0}$ | $\num{0}$ | $\num{0}$ | $\num{1}$ | $\num{1}$ | $\num{1}$ | $\num{0}$ |
[table:binar_stellenwert_dual:Valori posizionali del numero binario a otto cifre $\num{10001110}$]

Se si conoscono i valori posizionali, convertire i numeri binari nel sistema decimale è semplice. Prendiamo un esempio dalla tabella [ref:binar_stellenwert_dual]. Il numero binario $\num{10001110}$ deve essere convertito in un numero decimale.

1. Si scrive sopra ogni cifra del numero binario il suo valore posizionale.
2. Si sommano tutti i valori posizionali sotto i quali c'è un $\num{1}$: $128+8+4+2=142$

[question:EA206]
[question:EA207]
[question:EA208]

Su carta si possono scrivere numeri binari con tanti bit quanti se ne necessitano. Nell'elettronica digitale è diverso. L'hardware o il software impongono un numero fisso di posizioni, chiamato anche larghezza. Ad esempio, microcontrollori o computer hanno spesso larghezze di $\num{8}$, $\num{16}$, $\num{32}$ o $\qty{64}{\text{Bits}}$. Nella rappresentazione, i numeri binari vengono spesso riempiti con zeri davanti fino a raggiungere questa larghezza. Il valore del numero non cambia.

[question:EA205]

Una larghezza fissa limita l'intervallo di valori. Con un bit sono possibili due valori ($\num{0}$ e $\num{1}$), con due bit già quattro ($\num{00}$, $\num{01}$, $\num{10}$ e $\num{11}$) e con ogni bit aggiuntivo il doppio. Con $n$ bit si possono rappresentare $2^n$ numeri diversi.

[question:EA204]
[question:EA202]
[question:EA203]
