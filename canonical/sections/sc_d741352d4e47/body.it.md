Nel capitolo [sec:antennengewinn] abbiamo già conosciuto il radiatore isotropo (cfr. figura [ref:e_Kugelstrahler]). Il radiatore isotropo non è un'antenna reale, è un modello fisico per un radiatore che irradia l'energia in tutte le direzioni dello spazio in modo uniforme.

La potenza isotropica equivalente irradiata (EIRP) di un'antenna reale si riferisce al radiatore isotropo. In altre parole, la potenza irradiata di un'antenna reale viene confrontata con la potenza irradiata del radiatore isotropo. Per la potenza irradiata è rilevante solo l'energia che effettivamente raggiunge l'antenna. A causa dell'attenuazione del cavo ecc., la potenza del trasmettitore nel mondo reale non può essere completamente fornita all'antenna. Questa potenza persa non deve entrare nel calcolo della potenza irradiata. Il guadagno d'antenna nella direzione preferita è naturalmente parte del calcolo. In formule ciò significa:

$P_\mathrm{EIRP} = (P_\mathrm{Sender} - P_\mathrm{Verluste}) \cdot G_\mathrm{Antenne}$

Dove $G_\mathrm{Antenne}$ rappresenta qui il guadagno d'antenna. L'EIRP è quindi il prodotto della potenza che viene fornita direttamente all'antenna e del suo guadagno in una direzione, riferito al radiatore isotropo.

<margin>
[picture:751:e_Kugelstrahler:Radiatore isotropo al centro di una sfera, che produce la stessa potenza irradiata in tutti i punti della superficie sferica]
</margin>

<tip>
Prima dell'esame è bene familiarizzarsi bene con la propria calcolatrice. I calcoli e le formule delle varie domande vanno esercitati ripetutamente, per padroneggiare con sicurezza l'apparecchio e i passaggi di calcolo durante l'esame.
</tip>

[question:EG501]

Nella prossima domanda è fondamentale prestare attenzione ai segni delle operazioni. Le perdite vengono *sottratte* dalla potenza di trasmissione e poi *moltiplicate* per il fattore di guadagno ($G_\mathrm{Antenne}$). Poiché si deve calcolare la EIRP, il riferimento deve essere al radiatore isotropo.

[question:EG502]

---

Nel capitolo [sec:dezibel_1] si afferma che è utile calcolare con i valori in dB, poiché molti calcoli si semplificano notevolmente. Guadagni e attenuazioni possono essere semplicemente sommati o sottratti in decibel. La figura [ref:e_verstaerkung_daempfung] mostra un sistema radio con diversi stadi di guadagno e attenuazione. Il guadagno totale di questo sistema si ottiene sommando i singoli contributi: $\qty{-2}{\dB} + \qty{6}{\dB} - \qty{3}{\dB} + \qty{2}{\dB} = \qty{3}{\dB}$, che corrisponde a un fattore di potenza di $\num{2}$.

<margin>
[picture:439:e_verstaerkung_daempfung:Guadagni e attenuazioni in un sistema radio]
</margin>

---

Le seguenti domande richiedono il calcolo della EIRP. Per questo, si può utilizzare direttamente una formula, oppure – con un po' di pratica – i problemi possono essere risolti completamente a mente. Di seguito, quindi, mostreremo per lo più entrambi gli approcci.

La formula per calcolare l'EIRP si ricava dalla raccolta di formule ed è:

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_i-a}{\qty{10}{\dB}}}$

Dove $g_i$ è il guadagno d'antenna riferito al radiatore isotropo, mentre $a$ descrive l'attenuazione dovuta a cavi e dispositivi di adattamento.

<indepth>
Si ottiene la formula per $P_\mathrm{EIRP}$ riarrangiando opportunamente la formula del guadagno dalla raccolta di formule:
  
$g = 10 \cdot \log_{10}\left(\frac{P_2}{P_1}\right) \unit{\dB}$
  
Poiché occorre considerare anche un'attenuazione $a$, questa viene sottratta dal guadagno d'antenna. Per $P_1$ inseriamo la potenza del trasmettitore $P_\mathrm{Sender}$, poiché essa rappresenta la potenza d’ingresso, e per $P_2$ corrispondentemente $P_\mathrm{EIRP}$, dato che questa è la potenza d’uscita risultante.

$g-a = 10 \cdot \log_{10}\left(\frac{P_\mathrm{EIRP}}{P_\mathrm{Sender}}\right) \unit{\dB} \quad\quad\quad | : \qty{10}{\dB}$
  
Dividiamo entrambi i lati per $\qty{10}{\dB}$:
  
$\frac{g-a}{\qty{10}{\dB}} = \log_{10}\left(\frac{P_\mathrm{EIRP}}{P_\mathrm{Sender}}\right) \quad\quad\quad | 10^x$
  
Successivamente applichiamo $10^x$ su entrambi i lati per risolvere il logaritmo:
  
$10^{\frac{g-a}{\qty{10}{\dB}}} = \frac{P_\mathrm{EIRP}}{P_\mathrm{Sender}} \quad\quad\quad | \cdot P_\mathrm{Sender}$
  
Moltiplicando per $P_\mathrm{Sender}$ si ottiene la formula richiesta:
  
$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_i-a}{\qty{10}{\dB}}}$
</indepth>


[question:EG503]

Il primo metodo di calcolo utilizza la formula menzionata sopra. Poiché non ci sono perdite di potenza, l'attenuazione è $a=0$ e la formula si semplifica in:

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_i-a}{\qty{10}{\dB}}}= \qty{250}{\milli\watt} \cdot 10^{\frac{\qty{26}{\dBi}}{\qty{10}{\dB}}}= \qty{250}{\milli\watt} \cdot 398 \approx \qty{100}{\watt}$

---

Il secondo possibile metodo di calcolo sfrutta il fatto che i valori in dB possono essere «scomposti». Nella domanda, il guadagno d'antenna è $g = \qty{26}{\dBi}$. Nella raccolta di formule, nella tabella [ref:e_dezibel_leistungsfaktoren] si trova una panoramica dei fattori di potenza per valori dB importanti. Per $\qty{26}{\dB}$ non c'è una voce diretta. Poiché i livelli in decibel possono essere sommati, si può suddividere il valore in modo significativo:

$\qty{26}{\dBi} = \qty{20}{\dBi} + \qty{6}{\dB}$

Per $\qty{20}{\dB}$, nella tabella è indicato un fattore di potenza di $\num{100}$, per $\qty{6}{\dB}$ un fattore di $\num{4}$. Con ciò, la potenza isotropica equivalente irradiata può essere calcolata molto semplicemente:

$P_\mathrm{EIRP} = \qty{250}{\milli\watt} \cdot 100 \cdot 4 = \qty{100}{\watt}$

La risposta corretta è quindi $\qty{100}{\watt}$ EIRP.

<margin>
| c:dB | c:≈ Fattore di potenza |
| $\num{0}$ | $\num{1}$ |
| $\num{1,5}$ | $\sqrt{2} = 1,41$ |
| $\num{2,15}$ | $\num{1,64}$ |
| $\num{3}$ | $\num{2}$ |
| $\num{5}$ | $\sqrt{10} = 3,16$ |
| $\num{6}$ | $\num{4}$ |
| $\num{10}$ | $\num{10}$ |
| $\num{20}$ | $\num{100}$ |
[table:e_dezibel_leistungsfaktoren:Importanti fattori di potenza in dB]
</margin>

<tip>
Altri valori in decibel spesso utili si trovano nel capitolo [sec:dezibel_1].
</tip>



Nella prossima domanda possiamo procedere esattamente come nella domanda precedente.

[question:EG504]

---

Per molti radioamatori è difficile rispettare la distanza di sicurezza necessaria con una potenza di trasmissione di, ad esempio, $\qty{100}{\watt}$. In questi casi, l’operazione QRP è una soluzione. Anche con un apparecchio non-QRP è possibile ridurre la potenza d’uscita a un valore specifico, come mostrato nella figura [ref:e_ausgangsleistung_ic].

<margin>
[photo:229:e_ausgangsleistung_ic:In molti transceiver la potenza d’uscita può essere regolata in modo continuo, o come qui nell’IC-705 a piccoli passi.]
</margin>

[question:EG511]

L'antenna verticale indicata in questa domanda ha un guadagno di $g=\qty{5,15}{\dBi}$, le perdite del cavo sono trascurate, cioè $a = 0$. Se l'antenna non avesse guadagno ($\qty{0}{\dBi}$), la potenza di trasmissione dovrebbe semplicemente essere limitata a un massimo di $\qty{10}{\watt}$. La potenza irradiata sarebbe quindi solo $\qty{10}{\watt}$ EIRP. Tuttavia, poiché è presente un guadagno d'antenna di $\qty{5,15}{\dBi}$, la potenza di trasmissione deve essere ridotta di conseguenza. La potenza di trasmissione deve essere almeno $\qty{5,15}{\dB}$ inferiore a $\qty{10}{\watt}$.

Anche qui ci sono due possibili metodi di calcolo. Iniziamo con il metodo che utilizza la formula nota. In questo esercizio, tuttavia, non si cerca la potenza irradiata $P_\mathrm{EIRP}$, ma la potenza di trasmissione $P_\mathrm{Sender}$. Pertanto, dobbiamo riorganizzare la formula di conseguenza:

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_i-a}{\qty{10}{\dB}}} \quad\quad\quad | : 10^{\frac{g_i-a}{\qty{10}{\dB}}}$

Così si ottiene:

$ P_\mathrm{Sender} = \frac{P_\mathrm{EIRP}}{10^{\frac{g_i-a}{\qty{10}{\dB}}}} $

Sostituiamo i valori:

$ P_\mathrm{Sender} = \frac{\qty{10}{\watt}}{10^{\frac{\qty{5,15}{\dBi}}{\qty{10}{\dB}}}} = \frac{\qty{10}{\watt}}{3,27} \approx \qty{3,05}{\watt} $

Il calcolo con la calcolatrice dà $\qty{3,05}{\watt}$. Con una limitazione a $\qty{3}{\watt}$ si rispetta il valore limite di meno di $\qty{10}{\watt}$ EIRP.

Il secondo metodo di calcolo procede di nuovo scomponendo i valori in dB. Osservando il valore $g=\qty{5,15}{\dBi}$ si nota che questo valore può essere scomposto in 

$\qty{5,15}{\dBi} = \qty{3}{\dBi} + \qty{2,15}{\dB}$

può essere scomposta. Nella tabella [ref:e_dezibel_leistungsfaktoren] si trova il fattore per $\qty{2,15}{\dB}$ come $\num{1,64}$. Pertanto, per la massima potenza di trasmissione si ottiene:

$P_\mathrm{trasmettitore} = \frac{\qty{10}{\watt}}{2\cdot 1,64} = \frac{\qty{10}{\watt}}{3,28} \approx \qty{3}{\watt}$

Come previsto, qui otteniamo lo stesso risultato. Con $\qty{3}{\watt}$ si è dalla parte della sicurezza.

La prossima domanda si potrebbe risolvere di nuovo con la raccolta di formule, sostituendo $a=\qty{1}{\dB}$, ma è molto semplice da fare a mente.

[question:EG505]

Come descritto all'inizio della sezione, per la potenza irradiata EIRP si tiene conto del guadagno d'antenna ($\qty{11}{\dBi}$) e della potenza che effettivamente arriva all'antenna. La potenza di trasmissione viene attenuata di $\qty{1}{\dB}$ dal cavo, quindi l'intero sistema d'antenna ha un guadagno reale di $\qty{10}{\dBi}$. Nella nostra tabella [ref:e_dezibel_leistungsfaktoren] nella raccolta di formule, per $\qty{10}{\dB}$ è indicato il fattore $\num{10}$. Dalla potenza di trasmissione di $\qty{100}{\watt}$ si ottiene una potenza irradiata di $\qty{1000}{\watt}$.

Per la prossima domanda bisogna fare attenzione che viene utilizzata un'antenna a dipolo. Anche questa può essere calcolata molto semplicemente a mente.

[question:EG506]

Il guadagno di un'antenna a dipolo rispetto al radiatore sferico è di $\qty{2,15}{\dB}$. Ciò corrisponde al fattore $\num{1,64}$. Questo è riportato anche nella raccolta di formule:

$P_\mathrm{EIRP} = P_\mathrm{ERP} + \qty{2,15}{\dB}$

o come fattore:

$P_\mathrm{EIRP} = P_\mathrm{ERP} \cdot 1,64$

Dove $P_\mathrm{ERP}$ rappresenta la potenza irradiata riferita al dipolo.

Il guadagno del dipolo è di $\qty{2,15}{\dBi}$, che corrisponde esattamente all'attenuazione del cavo nella domanda. I due valori si compensano quindi. L'antenna a dipolo irradia $\qty{75}{\watt}$ EIRP.

Nella prossima domanda è nuovamente specificato un dipolo come antenna.

[question:EG507]

Si cerca la potenza isotropica equivalente irradiata $P_\mathrm{EIRP}$. In primo luogo, bisogna considerare l'attenuazione del cavo. Un'attenuazione di $\qty{10}{\dB}$ corrisponde a un rapporto di potenza di $\num{0,1}$. Con questo fattore di attenuazione e il fattore di guadagno dell'antenna del dipolo di $\num{1,64}$, si può quindi calcolare la potenza irradiata.

$P_\mathrm{EIRP} = \qty{100}{\watt} \cdot 0,1 \cdot 1,64 = \qty{16,4}{\watt}$


Per la prossima domanda, nella raccolta di formule si trova anche direttamente una formula applicabile. Poiché abbiamo un'antenna direzionale il cui guadagno è riferito al dipolo (ERP), per il calcolo di $P_\mathrm{EIRP}$ bisogna aggiungere ancora $\qty{2,15}{\dB}$:

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a+\qty{2,15}{\dB}}{\qty{10}{\dB}}}$

[question:EG508]

---

Sostituendo nella formula si può risolvere rapidamente la domanda. Ma si può anche fare a mente. Calcoliamo il guadagno totale del sistema e scomponiamolo di conseguenza:

$\qty{-2}{\dB} + \qty{5}{\dB} + \qty{2,15}{\dB} = \qty{3}{\dB} + \qty{2,15}{\dB}$ 

Ora possiamo leggere nuovamente i fattori dalla tabella:

$P_\mathrm{EIRP} = \qty{5}{\watt} \cdot 2 \cdot 1,64 = \qty{16,4}{\watt}$

Anche la prossima domanda può essere risolta allo stesso modo. Bisogna solo prestare attenzione al fatto che il guadagno è riferito al dipolo.

[question:EG509]

Calcoliamo nuovamente il guadagno totale e scomponiamo:

$\qty{-1}{\dB} + \qty{11}{\dB} + \qty{2,15}{\dB} = \qty{10}{\dB} + \qty{2,15}{\dB}$ 

Ora possiamo leggere nuovamente i fattori dalla tabella:

$P_\mathrm{EIRP} = \qty{0,6}{\watt} \cdot 10 \cdot 1,64 = \qty{9,8}{\watt}$

Nella domanda successiva è indicata un'antenna con un guadagno di $\qty{0}{\dB}$ riferito al dipolo. Ciò non significa altro che questa antenna è un dipolo.

[question:EG510]

Qui si può utilizzare nuovamente la formula dalla raccolta di formule:

$P_\mathrm{EIRP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a+\qty{2,15}{\dB}}{\qty{10}{\dB}}} = \qty{8,5}{\watt} \cdot 10^{\frac{\qty{0}{\dB}-\qty{1,5}{\dB}+\qty{2,15}{\dB}}{\qty{10}{\dB}}} = \qty{9,9}{\watt}$

A mente si può anche fare una stima: calcolando nuovamente il guadagno totale del sistema, questo è solo di $\qty{0,65}{\dB}$, quindi meno di $\qty{1}{\dB}$. Secondo la nostra tabella [ref:e_dezibel_leistungsfaktoren], $\qty{1}{\dB}$ corrisponde a un fattore di $\num{1,26}$. Il valore obiettivo deve quindi essere compreso tra $\qty{8,5}{\watt}$ e $\qty{10,71}{\watt}$. Solo i $\qty{9,9}{\watt}$ sono quindi possibili.
