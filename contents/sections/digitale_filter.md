Un vantaggio essenziale dell'elaborazione digitale dei segnali consiste nel fatto che le informazioni disponibili in forma digitale possono essere elaborate pressoché a piacere. Una sequenza di campioni di ingresso viene convertita in una sequenza di campioni di uscita mediante funzioni matematiche. Semplici filtri digitali, come passa-basso, passa-banda o passa-alto, possono essere realizzati in due modi diversi: come filtri FIR e come filtri IIR. FIR sta per *Finite Impulse Response* (risposta all'impulso finita) e IIR per *Infinite Impulse Response* (risposta all'impulso infinita).

La caratteristica principale dei filtri FIR è, come già indica la denominazione «finite» (in tedesco endlich), che solo un numero limitato di campioni di ingresso viene utilizzato per il calcolo di un campione di uscita. I filtri IIR, invece, utilizzano anche campioni di uscita già calcolati, che vengono reimmessi nell'ingresso del calcolo. Attraverso questa retroazione, un singolo campione di ingresso può teoricamente influenzare i successivi campioni di uscita per un tempo illimitato.

I filtri digitali possono essere implementati sia in software su un DSP che in hardware programmabile su un FPGA. Inoltre, esistono i cosiddetti front-end a segnale misto, che realizzano varie funzioni di elaborazione del segnale, come ad esempio filtri di decimazione, insieme a convertitori AD/DA in un unico chip, per eseguirle nel modo più efficiente dal punto di vista energetico e per scaricare le successive fasi di elaborazione del segnale.

[question:AF631]

<indepth>
[picture:1133:a_fir:Filtro FIR]

La figura [ref:a_fir] mostra schematicamente la struttura di un filtro FIR. Un campione di ingresso viene scritto in una memoria di ingresso. Ad ogni ciclo, i valori memorizzati vengono spostati in avanti di una posizione di memoria come in un registro a scorrimento. I prelievi delle singole posizioni di memoria vengono moltiplicati per i corrispondenti coefficienti del filtro e successivamente sommati. Il risultato viene emesso come campione di uscita.

Supponendo che i quattro coefficienti del filtro abbiano ciascuno il valore $\frac{1}{4}$, gli ultimi quattro campioni di ingresso vengono moltiplicati ciascuno per $\frac{1}{4}$ e poi sommati. Il campione di uscita è quindi la media degli ultimi quattro campioni di ingresso. Un tale filtro è anche chiamato *media mobile*.

Una sequenza di ingresso $0,0,0,4,0,0,0,0$ porta quindi alla sequenza di uscita $0,0,0,1,1,1,1,0$.

Il filtro smorza quindi le variazioni rapide, cioè le componenti ad alta frequenza del segnale di ingresso. Le variazioni lente, ovvero le basse frequenze, vengono in gran parte lasciate passare, mentre le variazioni rapide, ovvero le componenti ad alta frequenza, vengono attenuate. Una media mobile agisce quindi come un filtro passa-basso digitale molto semplice.

Il filtro esegue un'operazione chiamata convoluzione, che tra l'altro è anche la base di molte reti neurali che alimentano l'intelligenza artificiale.
</indepth>

<indepth>
Definizione dell'*FPGA*: Vedi approfondimento nella
sezione [sec:sende_empfangsketten].
</indepth>
