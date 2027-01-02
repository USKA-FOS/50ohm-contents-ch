In un ricevitore, al cui ingresso sono presenti due forti segnali RF, possono essere causate interferenze da intermodulazione o modulazione incrociata.
Nel caso dell'intermodulazione, questo effetto si manifesta in modo tale che, a causa del comportamento non lineare dello stadio del ricevitore (funzionamento nella regione di non linearità), simile a quanto avviene in un mixer, vengono generate frequenze aggiuntive indesiderate. Queste possono sovrapporsi e disturbare i segnali ricevuti desiderati.
Nel caso della modulazione incrociata, questo effetto si manifesta in modo tale che il segnale ricevuto desiderato viene influenzato dalla modulazione di un forte segnale AM adiacente in frequenza. Ciò rende udibile la modulazione del trasmettitore adiacente nel segnale ricevuto e lo disturba.

[question:AF217]
[question:AF219]
[question:AF222]
[question:AF218]

Per sopprimere un forte segnale indesiderato già prima dell'ingresso del ricevitore, può essere d'aiuto, ad esempio, un circuito trappola, sintonizzato sulla frequenza esatta del segnale disturbante, posto prima dell'ingresso del ricevitore.

[question:AF223]

La robustezza ai segnali forti di un ricevitore può essere descritta dal cosiddetto punto di intercezione del terzo ordine (IP3). È una misura del punto in cui i prodotti di miscelazione indesiderati del terzo ordine raggiungono il valore di ampiezza del segnale d'ingresso. Più alto è l'IP3 di un ricevitore, maggiori segnali può elaborare ancora senza disturbi.

<indepth>
In questa approfondimento consideriamo l'IP3 come parametro caratteristico per la robustezza ai segnali forti di un ricevitore. In generale, i prodotti di miscelazione nascono da non linearità in amplificatori, mixer o altri stadi del ricevitore. Con due segnali d'ingresso $f_1$ e $f_2$ possono sorgere prodotti di intermodulazione della forma

$f_\text{mix} = \left| m \cdot f_1 \pm n \cdot f_2 \right|$

dove $m,n \in \mathbb{N}_0$ e non entrambi i coefficienti possono essere zero contemporaneamente. L'ordine di un tale prodotto di miscelazione risulta dalla somma dei coefficienti:

$\text{Ordnung} = m+n$

Particolarmente critici sono i prodotti di intermodulazione del terzo ordine, poiché spesso si trovano di nuovo vicino ai segnali d'ingresso originali. Per questo possono cadere nella banda di ricezione desiderata e sono poi difficili o impossibili da rimuovere con filtri successivi.

Nella seguente figura [ref:a_intermodulation] è rappresentata l'intermodulazione di due segnali $f_1$ e $f_2$. I prodotti di intermodulazione del terzo ordine sono particolarmente evidenziati:

[picture:1095:a_intermodulation:Intermodulazione di due segnali $f_1$ e $f_2$]

È importante: questi prodotti di intermodulazione non vengono ricevuti dall'esterno, ma nascono nel ricevitore a causa del comportamento non lineare. Con un test a due toni si può esaminare la linearità di un ricevitore. Per questo vengono immessi due segnali d'ingresso definiti. Se oltre a questi due segnali fondamentali compaiono nel spettro, ad esempio nel diagramma a cascata, prodotti di intermodulazione del terzo ordine, questo è un indicatore di comportamento non lineare.

La figura [ref:a_zweitontest] mostra un test a due toni con uno sweep di potenza, in cui i prodotti di intermodulazione del terzo ordine diventano chiaramente visibili.

[picture:1096:a_zweitontest:Test a due toni con sweep di potenza]

Tracciando la potenza d'uscita rispetto alla potenza d'ingresso, i segnali fondamentali nella regione lineare salgono con una pendenza di $1{:}1$. I prodotti di intermodulazione del terzo ordine salgono invece con una pendenza di $3{:}1$. Estendendo le regioni lineari di queste due curve, si ottiene un punto di intersezione teorico. Questo punto viene chiamato IP3, cioè punto di intercezione del terzo ordine.

L'IP3 descrive quindi il punto estrapolato in cui i prodotti di intermodulazione del terzo ordine raggiungerebbero teoricamente la stessa potenza d'uscita dei segnali fondamentali. Nella pratica questo punto di solito non viene raggiunto, perché il ricevitore entra prima in compressione o saturazione.

Più alto è l'IP3 di un ricevitore, migliore è la sua robustezza ai segnali forti. Un alto IP3 significa che anche forti segnali vicini possono essere elaborati senza che si generino prodotti di intermodulazione disturbanti nella banda di ricezione desiderata.
</indepth>

<indepth>

**Esempio di calcolo**

Se i segnali $f_1$ e $f_2$ vengono miscelati da una non linearità, nascono per combinazioni matematiche (somme e differenze dei multipli delle frequenze originali secondo la formula sopra $m \cdot f_1 \pm n \cdot f_2$) nuovi prodotti di frequenza:

*Interpretazione della formula generale*

- **2° ordine:** Prodotti come $f_1 + f_2$, $f_2 - f_1$, $2f_1$ o $2f_2$ (questi di solito si trovano lontano dai segnali fondamentali e sono facili da filtrare).

- **3° ordine (IM3):** Prodotti come $2f_1 - f_2$ e $2f_2 - f_1$. Si trovano molto vicino alle frequenze originali, possono essere difficilmente filtrati e sono la causa principale di disturbi nei sistemi radio e di comunicazione.

- **Ordini superiori:** 5° ordine ecc. (tipicamente perdono rapidamente potenza).

**Esempio numerico per IM3**
  
Quali frequenze di trasmissione causerebbero un segnale prodotto per intermodulazione in un ricevitore sintonizzato su 145,7 MHz, se una stazione vicina («disturbatore») trasmette su 145,52 MHz?

**Procedimento di soluzione:**
Cercate sono le due frequenze che insieme alla frequenza del disturbatore danno un prodotto di miscelazione del terzo ordine che cade sulla frequenza di ricezione.

1. Combinazione
$f_{\mathrm{IM3}} = 2f_1 - f_2$

$145{,}700=2\cdot145{,}520-f_2$
$f_2=145{,}340\,\mathrm{MHz}$

2. Combinazione
$f_{\mathrm{IM3}} = 2f_2 - f_1$

$145{,}700=2f_2-145{,}520$
$f_2=145{,}610\,\mathrm{MHz}$

Il prodotto di intermodulazione indesiderato che si forma deve cadere sulla frequenza di ricezione,
altrimenti non disturbarebbe. O detto diversamente: quali (due) frequenze danno insieme al segnale del disturbatore un prodotto di intermodulazione del terzo ordine che cade esattamente sulla frequenza di ricezione?
</indepth>

<unit>
Abbreviazioni
  
- IM3 indica prodotti di intermodulazione del terzo ordine

- IP3 indica il punto di intercezione quando si estrapola la curva nella figura [ref:a_zweitontest]. L'IP3 è una misura della robustezza ai segnali forti di un ricevitore.
</unit>

[question:AF221]

Per ridurre la formazione di prodotti di miscelazione indesiderati nell'ingresso del ricevitore a causa di segnali forti, può essere inserito un attenuatore commutabile all'ingresso del ricevitore. In questo modo si riducono i prodotti di intermodulazione e la modulazione incrociata nel ricevitore. Il segnale utile viene ridotto solo del fattore dell'attenuatore - i prodotti di miscelazione disturbanti vengono invece attenuati, a causa delle condizioni matematiche nel processo di miscelazione, di un fattore $\num{3}$ (3° ordine) in $\unit{\dB}$. Ad esempio, un attenuatore di $\qty{10}{\dB}$ riduce il segnale utile solo di $\qty{10}{\dB}$, mentre i prodotti di miscelazione indesiderati vengono già attenuati di $\qty{30}{\dB}$.

[question:AF220]
