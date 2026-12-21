Nella sezione [sec:vna_1] abbiamo già conosciuto l'*analizzatore vettoriale di rete* (VNA) (cfr. figura [ref:a_vna_swr]). Nel corso per HB9 vogliamo esaminare più da vicino il suo funzionamento.

Per una misurazione, il VNA genera innanzitutto un segnale RF con una frequenza di partenza definita e lo invia al dispositivo in prova, ad esempio un'antenna o un circuito oscillante. Successivamente misura il segnale che ritorna dal dispositivo in prova, ovvero il segnale riflesso. Vengono acquisite sia la sua ampiezza che la sua fase. Per ridurre l'influenza dei disturbi, per un punto di frequenza possono essere effettuate e mediate più misurazioni.

Dopo la misurazione, la frequenza viene aumentata di un passo definito e la procedura viene ripetuta. In questo modo il VNA percorre passo dopo passo l'intero intervallo dalla frequenza di partenza a quella di arresto. Questo processo è anche chiamato *sweep di frequenza*, o in passato talvolta anche *wobbeln*.

Dai valori misurati per i singoli punti di frequenza, il VNA può determinare e rappresentare in funzione della frequenza diverse grandezze. Queste includono, ad esempio, l'impedenza del dispositivo in prova e il rapporto d’onda stazionaria (ROS). In questo modo è possibile riconoscere immediatamente a quali frequenze un'antenna è ben adattata o presenta una risonanza.

<margin>
[photo:323:a_vna_swr:Misurazione del ROS di un'antenna filare alimentata all'estremità. Il ROS è quasi $1$ a $\qty{14}{\mega\hertz}$]
[picture:526:a_vna_swr_2:Possibile andamento del ROS di un'antenna.]
</margin>

[question:AI201]
[question:AI202]
[question:AI203]

---

Una possibile forma di visualizzazione del VNA è la suddivisione dell'impedenza in componente attiva e reattiva (resistenza attiva $R$ e reattanza $X$). La resistenza attiva è spesso indicata in $\unit{\ohm}$ e la reattanza talvolta anche come $j\unit{\ohm}$. Le visualizzazioni di diversi dispositivi non sono uniformi. La $j$ proviene da una notazione dell'elettrotecnica in cui questa rappresenta la cosiddetta unità immaginaria ($i$) della matematica. Reattanze positive indicano un comportamento induttivo e reattanze negative un comportamento capacitivo.

<indepth>
I *numeri immaginari* sono uno strumento popolare in elettrotecnica e matematica. Per poter risolvere equazioni come $x^2 = -1$, è stata inventata una cosiddetta unità immaginaria ($i$), che moltiplicata per se stessa dà un numero negativo: $i^2 = -1$. Nessun numero reale soddisfa una tale equazione, poiché un numero negativo per un numero negativo dà un numero positivo. Per questo motivo $i$ viene definita «immaginaria». Questo numero «inventato» moltiplicato per se stesso dà un numero negativo, cioè $-1$. Sommando numeri reali (ad es. $54$) con un numero immaginario (ad es. $-12i$), si ottiene un numero complesso: $54 - 12i$. Un numero complesso può essere utilizzato, ad esempio, per descrivere la componente attiva e reattiva di una resistenza. È anche possibile convertire i numeri complessi in un'ampiezza e una fase. Invece della lettera $i$, in elettrotecnica si usa la lettera $j$, per evitare confusione con il simbolo $i$ (per le correnti).
</indepth>

[question:AI204]
[question:AI205]
[question:AI206]

---

Molti VNA hanno la possibilità di rappresentare graficamente l'andamento del ROS in funzione della frequenza. Se la frequenza di risonanza di un'antenna è troppo bassa, si sa che questa dovrebbe essere accorciata. Se è troppo alta, allora l'antenna dovrebbe essere allungata.

[question:AI207]
[question:AI208]
