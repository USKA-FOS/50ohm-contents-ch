Il terzo componente passivo nella tecnica radio – dopo la *resistenza* e il *condensatore* – è la *bobina*. Diversi tipi di bobine e i loro simboli circuitali sono mostrati nelle figure [ref:e_spulen] e [ref:e_schaltsymbole_spulen]. Come abbiamo già imparato nel capitolo sul campo magnetico, in una bobina si genera un campo magnetico non appena una corrente elettrica scorre attraverso di essa. La forma costruttiva più semplice di una bobina è la cosiddetta *bobina cilindrica* diritta, come mostrata nella figura [ref:e_spule_Aufbau].

<margin>
[photo:207:e_spulen:Diverse forme costruttive di bobine]
[picture:942:e_schaltsymbole_spulen:Simboli circuitali per diversi tipi di bobine]
[picture:948:e_spule_Aufbau:Struttura di una bobina]
</margin>

---

Una bobina cilindrica ha una cosiddetta *induttanza* $L$, che si calcola con la seguente formula:

$L = \frac{\mu_0 \cdot \mu_r \cdot N^2 \cdot A_S}{l}$

Esaminando la struttura di una bobina, si trovano quindi le seguenti grandezze:
1. $\mu_0$ è la *permeabilità del vuoto*, una costante naturale con il valore $\qty{1,2566e-6}{\henry\per\metro}$. Il valore può sempre essere consultato nella raccolta di formule.
2. $\mu_r$ è una costante del materiale, poiché il nucleo della bobina può essere costituito da un materiale speciale in grado di amplificare i campi magnetici.
3. Il numero $N$ di *spire della bobina* in filo di rame smaltato o filo di rame argentato.
4. $A_S$ indica l'area della sezione trasversale del nucleo della bobina.
5. Lunghezza della bobina $l$

[question:EA102]

<indepth>
La lettera della formula $L$ è stata scelta in onore del professor Emil Lenz (1804–1864) di San Pietroburgo, che formulò la regola di Lenz che porta il suo nome.
</indepth>

<unit>
Una bobina possiede l'*induttanza* $L$ con l'unità $\qty{1}{\volt\second\per\ampere}$, solitamente indicata in *henry* ($\unit{\henry}$). L'unità prende il nome dal fisico americano *Joseph Henry* (1797–1878). Si ha un'induttanza di $\qty{1}{\henry}$ quando una variazione di corrente di $\qty{1}{\ampere}$ entro un secondo provoca una tensione di autoinduzione di $\qty{1}{\volt}$. Nella pratica, i valori delle induttanze sono generalmente molto inferiori e vengono tipicamente indicati in $\unit{\milli\henry}$, $\unit{\micro\henry}$ o $\unit{\nano\henry}$.
</unit>

---

Utilizzando la formula e le seguenti relazioni qualitative, è già possibile risolvere una serie di domande d'esame:

1. L'*induttanza* aumenta quadraticamente con il numero di spire. Se il numero di spire viene raddoppiato, l'*induttanza* aumenta di quattro volte.
2. Se la bobina viene compressa, l'*induttanza* $L$ aumenta.
3. Se l'area della sezione trasversale viene aumentata, l'*induttanza* $L$ aumenta.
4. Se il campo magnetico nella bobina viene amplificato da un materiale adatto, magneticamente conduttivo (ad esempio ferro), l'*induttanza* $L$ aumenta.

[question:EC305]

Se si comprime la bobina, $l$ diminuisce. Di conseguenza, l'*induttanza* $L$ aumenta.

[question:EC306]

Se si raddoppia la lunghezza della bobina $l$, l'*induttanza* $L$ deve dimezzarsi.

[question:EC307]

Se il numero di spire $N$ viene raddoppiato, l'*induttanza* $L$ quadruplica.

Se il numero di spire viene ridotto, l'*induttanza* diminuisce, ma anche con mezza spira o un quarto di spira e persino con un semplice pezzo di filo, è presente una piccola induttanza parassita.

[question:EC304]

---

Definiamo *ferromagnetici* una particolare classe di materiali che a livello atomico contengono piccoli magneti elementari, che si orientano sotto l'influenza di un campo magnetico esterno e quindi aumentano fortemente la *densità di flusso magnetico* (con la quale però non ci occuperemo in questo momento). Tra gli elementi chimici puri, solo ferro, cobalto e nichel sono ferromagnetici.

<indepth>
$\mu_r$, detta anche *permeabilità relativa*, è molto grande nei materiali ferromagnetici (nel ferro, ad esempio, nell'intervallo $300\dots\num{10000}$).
</indepth>


[question:EB204]

Se si introduce un materiale ferromagnetico come il ferro nella bobina, il campo magnetico viene amplificato e l'*induttanza* aumenta.

Se invece introduciamo in una bobina cilindrica un nucleo di un metallo buon conduttore (non ferromagnetico) come *alluminio* o *rame*, l'*induttanza* della bobina diminuisce. Ciò è dovuto al fatto che il campo magnetico ad alta frequenza della bobina induce nel nucleo delle correnti, le cosiddette correnti parassite. Queste correnti secondarie generano a loro volta campi magnetici che si oppongono al campo magnetico della bobina. Pertanto, l'*induttanza* diminuisce. Il campo magnetico all'interno del nucleo viene così ridotto.

[question:EB205]

---

Come per il condensatore, osserviamo prima il comportamento della bobina in corrente continua: la bobina viene collegata tramite una *resistenza in serie* a una sorgente di *tensione continua*, come mostrato nella figura [ref:e_spule_einschalten]. Al momento dell'accensione, l'aumento della corrente viene inizialmente ritardato, in modo che la corrente non salti bruscamente, ma aumenti gradualmente fino al suo valore massimo.

La causa di ciò è la regola di Lenz: durante l'aumento della corrente, la bobina genera una tensione di autoinduzione che si oppone alla variazione di corrente – e quindi alla causa. Ciò limita l'aumento della corrente. Poiché all'inizio non scorre ancora corrente, quasi tutta la tensione applicata cade inizialmente ai capi della bobina. Con l'aumentare della corrente, questa tensione di induzione diminuisce, mentre la corrente continua a salire.

Una volta raggiunto lo stato stazionario, la bobina si comporta in corrente continua approssimativamente come un pezzo di filo. La tensione ai suoi capi è quindi praticamente zero. L'andamento temporale della tensione ai capi della bobina è mostrato nella figura [ref:e_spule_einschalten_spannung].

<margin>
[picture:1016:e_spule_einschalten:Circuito per lo studio di una bobina]
</margin>
<margin>
[picture:186:e_spule_einschalten_spannung:Andamento della tensione durante l'accensione]
</margin>

[question:EC301]

---

Al momento dello spegnimento, la tensione di autoinduzione vuole mantenere il flusso di corrente. La bobina agisce quindi come un generatore, la cui tensione di induzione si genera con polarità opposta a quella precedente. Pertanto, la bobina si comporta esattamente in modo opposto al condensatore. Questi processi possono essere ben osservati utilizzando un oscilloscopio come nella figura [ref:e_Spulenstrom].

<margin>
[photo:257:e_Spulenstrom:Comportamento all'accensione e allo spegnimento della tensione della bobina e della corrente della bobina]
</margin>

Le bobine possono quindi essere utilizzate anche per creare un *ritardo*. Nella domanda seguente, il flusso di corrente attraverso la lampada 2 aumenta più lentamente rispetto a quello attraverso la lampada 1, poiché è presente una bobina in serie la cui tensione di autoinduzione fa aumentare la corrente di accensione solo lentamente.

[question:EC302]

Similmente al condensatore, una bobina si comporta in modo diverso se collegata a *tensione continua* o a *tensione alternata*. Nella tecnica radio, è particolarmente importante il comportamento in *tensione alternata*. Pertanto, esaminiamo ora il comportamento in corrente alternata.

La bobina mostra, similmente a un condensatore, un'*impedenza* $X_{\textrm{L}}$, cioè, nonostante il filo della bobina abbia solo una piccola *resistenza* ohmica (resistenza del conduttore), scorre una corrente, che però diminuisce con l'aumentare della *frequenza* della *tensione alternata*:

$X_{L} = \omega \cdot L = 2\cdot\pi\cdot f \cdot L$

Dalla formula si può vedere che l'*impedenza* aumenta con l'aumentare della *frequenza* e diminuisce con la diminuzione della *frequenza*.

[question:EC303]
