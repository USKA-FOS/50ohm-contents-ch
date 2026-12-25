Nella sezione [sec:naeherungsformel_1] abbiamo già conosciuto una formula approssimativa per calcolare la distanza di sicurezza da un'antenna:

$d = \frac{\sqrt{\qty{30}{\ohm}\cdot P_{\textrm{EIRP}}}}{E}$

Questa formula può essere applicata a molte forme di antenna, se la condizione

$d > \frac{\lambda}{2\pi}$

è soddisfatta, cioè se ci troviamo al di fuori del campo vicino reattivo. Di seguito consideriamo da dove provengono questa limitazione e il valore di $\qty{30}{\ohm}$ che compare nella formula.

In forma generale, la formula approssimativa è:

$d = \frac{\sqrt{\dfrac{Z_0}{4\pi}\cdot P_{\textrm{EIRP}}}}{E}$

Qui $Z_0$ denota l'impedenza d’onda dello spazio libero. Come abbiamo visto nella sezione [sec:nahfeld], questa si avvicina al valore del campo lontano con l'aumentare della distanza dall'antenna

$Z_0 \approx \qty{120\pi}{\ohm} \approx \qty{377}{\ohm}$

(cfr. figura [ref:a_feldwellenwiderstand]). Sostituendo questo valore nell'espressione $\frac{Z_0}{4\pi}$, otteniamo:

$\frac{Z_0}{4\pi} \approx \frac{\qty{120\pi}{\ohm}}{4\pi} = \qty{30}{\ohm}$

Da ciò deriva la formula approssimativa nota dalla sezione [sec:naeherungsformel_1]. Allo stesso tempo diventa chiaro perché non può essere utilizzata nel campo vicino reattivo: lì l'impedenza d’onda non è costante, ma dipende fortemente dalla distanza, dalla forma dell'antenna e dalla direzione considerata. Per i calcoli nel campo vicino reattivo, cioè per distanze $d \le \frac{\lambda}{2\pi}$, sono quindi generalmente necessari calcoli più dettagliati, simulazioni numeriche o misurazioni.

<margin>
[picture:1116:a_feldwellenwiderstand:Andamento dell'impedenza d’onda nelle regioni di campo vicino e campo lontano (logaritmico).]
</margin>

Se la formula approssimativa del campo lontano viene applicata a un'antenna dipolo già nel campo vicino radiativo, di solito si ottiene una distanza di sicurezza maggiore di quella effettivamente necessaria. Lì l'impedenza d’onda è inferiore a $\qty{377}{\ohm}$, mentre la formula approssimativa utilizza il valore più alto del campo lontano. Il risultato è quindi conservativo e sta dalla parte della sicurezza.

Per le antenne magnetiche e le antenne elettricamente molto corte, tuttavia, questo non vale. La figura [ref:a_feldwellenwiderstand] mostra ad esempio che l'impedenza d’onda di un'antenna a loop magnetico nel campo vicino radiativo può essere significativamente superiore a $\qty{377}{\ohm}$. In questo caso, la formula approssimativa del campo lontano darebbe una distanza di sicurezza troppo piccola. Pertanto, per tali antenne devono essere utilizzati altri metodi, ad esempio programmi speciali per il calcolo del campo vicino (simulazioni) o misurazioni.

[question:AK103]

Per il calcolo delle distanze di protezione delle persone, al di fuori del campo vicino reattivo – tranne che per le antenne magnetiche e quelle elettricamente molto corte – può essere utilizzata la nota formula approssimativa. Questo permette spesso di evitare misurazioni o simulazioni complesse. Soprattutto nell'uso portatile, essa consente una rapida stima approssimativa della distanza di sicurezza necessaria.
