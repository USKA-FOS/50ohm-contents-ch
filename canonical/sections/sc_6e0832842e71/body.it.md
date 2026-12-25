Un segnale ideale puramente sinusoidale consiste solo nella sua *onda fondamentale*, chiamata anche *1ª armonica*. Non appena un segnale si discosta anche solo leggermente dalla forma sinusoidale, contiene *multipli interi* della sua oscillazione fondamentale, chiamati anche *armoniche superiori o armoniche*. È importante distinguere tra i due termini armoniche superiori e armoniche.

La figura [ref:zusammenhang_oberwellen_harmonische] e la tabella [ref:a_harmonische] mostrano la relazione tra armoniche superiori e armoniche, che basta memorizzare una volta. La 1ª armonica superiore corrisponde alla 2ª armonica dell'oscillazione fondamentale e si trova al doppio della frequenza dell'oscillazione fondamentale. La 2ª armonica superiore corrisponde alla 3ª armonica dell'oscillazione fondamentale e si trova al triplo della frequenza dell'oscillazione fondamentale. Secondo questo principio, tutte le armoniche e le armoniche superiori sono riferite all'onda fondamentale e numerate con un numero d'ordine $N$.

<margin>
[picture:869:zusammenhang_oberwellen_harmonische:Relazione tra armoniche superiori e armoniche]

| l: Multiplo della frequenza fondamentale | l: Armonica | l: Armonica superiore |
| $f_0$ | 1 | – |
| $2 \cdot f_0$ | 2 | 1 |
| $3 \cdot f_0$ | 3 | 2 |
| $4 \cdot f_0$ | 4 | 3 |
[table:a_harmonische:Armoniche e armoniche superiori]
</margin>

<indepth>
A seconda del tipo di distorsione di un segnale, nel suo spettro di frequenza si generano proporzionalmente più armoniche superiori pari o dispari. Segnali rettangolari, che ad esempio si generano per sovraeccitazione di stadi amplificatori (in cui le punte delle ampiezze vengono limitate e appiattite), contengono armoniche dispari, cioè armoniche superiori pari.

<webonly>
[include:applet_rectangle]

Nei punti di discontinuità, l'approssimazione di Fourier mostra il cosiddetto fenomeno di Gibbs: anche con molte armoniche, rimane una piccola oscillazione sopra e sotto.
</webonly>

Segnali a dente di sega contengono sia armoniche pari che dispari.
</indepth>

[question:AB403]
[question:AB401]
[question:AB402]

Se è nota la frequenza fondamentale di un segnale, la frequenza della $N$-esima armonica si ottiene moltiplicando la frequenza fondamentale per il numero d'ordine $N$:

$f_N = N \cdot f_0$

Per la $N$-esima armonica superiore vale invece:

$f_\mathrm{Oberwelle,N} = (N+1)\cdot f_0$

[question:AJ201]
[question:AJ205]
[question:AJ202]
[question:AJ206]

Anche se un segnale appare inizialmente sinusoidale sull'oscilloscopio, può comunque contenere componenti di armoniche superiori significative (cioè armoniche dell'onda fondamentale). Per valutare quantitativamente e qualitativamente la componente di armoniche superiori di un segnale, è necessario un *analizzatore di spettro*, che può rappresentare il segnale nel dominio della frequenza (frequency-domain) e rappresentare i valori di ampiezza delle singole armoniche superiori in modo logaritmico, in modo che la loro quota sul segnale totale sia misurabile.

[question:AI615]
[question:AI614]
