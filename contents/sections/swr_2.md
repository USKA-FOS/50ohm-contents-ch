%  #20 da considerare. Formula non nella raccolta di formule.

Abbiamo imparato: se un'antenna è perfettamente adattata alla linea di alimentazione (ad esempio un cavo coassiale), il rosmetro indica il valore 1. Questo è il caso migliore possibile, poiché tutta la potenza di trasmissione viene assorbita dall'antenna e nessuna potenza viene riflessa verso il trasmettitore. Se invece non è collegata alcuna antenna o la linea di trasmissione è interrotta o in cortocircuito, il valore del ROS tende all'infinito ($\infty$). In questi casi, la potenza di trasmissione viene riflessa quasi completamente. Una tale riflessione totale può, nel peggiore dei casi, portare al danneggiamento dello stadio finale del trasmettitore. Qui approfondiamo ora l'argomento e conosciamo anche valori tra $\num{1}$ e $\infty$.

Il rapporto d’onda stazionaria (ROS), come simbolo di formula $s$, può essere calcolato dalla potenza incidente $P_\text{V}$ e dalla potenza riflessa $P_\text{R}$. La relazione corrispondente è:

$s = \frac{\sqrt{P_\text{V}}+\sqrt{P_\text{R}}} { \sqrt{P_\text{V}}-\sqrt{P_\text{R}}}$

Se ad esempio il trasmettitore emette una potenza di $P_\text{V}=\qty{100}{\watt}$, e $P_\text{R}=\qty{25}{\watt}$ vengono riflessi dall'antenna in direzione del trasmettitore, si ottiene:

$s = \frac{\sqrt{100}+\sqrt{25}}{\sqrt{100}-\sqrt{25}} = \frac{10+5}{10-5} = \frac{15}{5} = 3$

Ciò significa che un ROS di $\num{3}$ corrisponde a una riflessione di $\frac{\qty{25}{\watt}}{\qty{100}{\watt}}=\qty{25}{\percent}$. Ulteriori corrispondenze sono mostrate nella tabella [ref:e_swr_werte].

<margin>
| l: ROS | l: Potenza riflessa |
| $\num{1}$ | $\qty{0}{\percent}$ |
| $\num{1,5}$ | $\qty{4}{\percent}$ |
| $\num{2}$ | $\qty{11,1}{\percent}$ |
| $\num{2,5}$ | $\qty{18,4}{\percent}$ |
| *$\num{3}$* | *$\qty{25}{\percent}$* |
| $\num{4}$ | $\qty{36}{\percent}$ |
| $\num{6}$ | $\qty{51}{\percent}$ |
| $\num{10}$ | $\qty{66,9}{\percent}$ |
| $\num{20}$ | $\qty{81,9}{\percent}$ |
| $\infty$ | $\qty{100}{\percent}$ |
[table:e_swr_werte:Valori del ROS in relazione alla potenza riflessa]
</margin>

---

<tip>
Per rispondere alle seguenti domande è sufficiente sapere che un rapporto d’onda stazionaria di $\num{3}$ corrisponde a una riflessione del $\qty{25}{\percent}$ dell'energia, cioè l'onda riflessa trasporta un quarto dell'energia dell'onda incidente. Di conseguenza, solo il $\qty{75}{\percent}$ dell'energia viene emesso alla fine della linea, ad esempio a un'antenna o a una resistenza di perdita (quindi non riflesso).
</tip>


<indepth>
Derivazione della formula del ROS basata sulla potenza qui utilizzata, secondo la raccolta di formule dell'UFCOM.
Si può anche semplicemente usare la formula sopra. Non è richiesta la comprensione della derivazione! 😉

1. Base di partenza (raccolta di formule UFCOM)

La raccolta di formule dell'UFCOM definisce il rapporto d’onda stazionaria ($s$) e il coefficiente di riflessione ($|r|$) attraverso le seguenti due equazioni:

$s = \frac{1 + |r|}{1 - |r|}$

$|r| = \frac{\sqrt{P_\text{r}}}{\sqrt{P_\text{d}}}$

---

2. Derivazione

Per semplificare la frazione per $s$ e sostituire il $|r|$, si moltiplica mentalmente ogni termine al numeratore e al denominatore direttamente per $\sqrt{P_\text{d}}$. In questo modo il denominatore di $|r|$ si cancella immediatamente:

1. Dall'$1$ si ottiene:

$1 \cdot \sqrt{P_\text{d}} = \sqrt{P_\text{d}}$
   
2. Dal $|r|$ si ottiene:

$\frac{\sqrt{P_\text{r}}}{\sqrt{P_\text{d}}} \cdot \sqrt{P_\text{d}} = \sqrt{P_\text{r}}$

Inserendo questi termini direttamente nell'equazione del ROS, si ottiene immediatamente:

$s = \frac{\sqrt{P_\text{d}} + \sqrt{P_\text{r}}}{\sqrt{P_\text{d}} - \sqrt{P_\text{r}}}$

---

3. Adattamento alla notazione qui utilizzata

Sostituendo i nomi delle variabili ($s \rightarrow \text{ROS}$ e $P_\text{d} \rightarrow P_\text{v}$ per la potenza incidente) si ottiene esattamente la formula obiettivo:

$\text{ROS} = \frac{\sqrt{P_\text{v}} + \sqrt{P_\text{r}}}{\sqrt{P_\text{v}} - \sqrt{P_\text{r}}}$
</indepth>

[question:EG401]
[question:EG402]
[question:EG403]

