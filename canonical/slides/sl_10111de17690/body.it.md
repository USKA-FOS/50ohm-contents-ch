## Situazione iniziale: ASK e PSK

* Con ASK e PSK si possono utilizzare più simboli per trasmettere più *bit per simbolo*
* Con un numero molto elevato di simboli, tuttavia, i possibili stati del *segnale* si avvicinano sempre di più
* Il *ricevitore* deve quindi essere in grado di riconoscere differenze più piccole
* Il *metodo di modulazione* diventa più suscettibile alle interferenze

<note>
Inizialmente sembra ovvio utilizzare semplicemente sempre più *ampiezze* o posizioni di *fase*. In questo modo si possono trasmettere più *bit per simbolo*, ma allo stesso tempo diventa più difficile per il *ricevitore* distinguere con sicurezza i singoli simboli l'uno dall'altro.
</note>

---

## Modulazione di ampiezza in quadratura (QAM)

* Trucco: non viene modificato solo *un* parametro
* QAM combina diverse
  * *ampiezze* e
  * posizioni di *fase*
* Un simbolo corrisponde a una specifica combinazione di *ampiezza* e *fase*

<fragment>
Con la stessa *velocità di simbolo* è possibile trasmettere più bit al *secondo*.
</fragment>

<note>
Invece di dover distinguere, ad esempio, molte *ampiezze* diverse con ASK, la QAM utilizza contemporaneamente due gradi di libertà: *ampiezza* e *fase*.

In questo modo, già con un numero relativamente piccolo di valori diversi è possibile generare un numero maggiore di simboli differenti.
</note>

--- style="font-size: 0.7em;"
## Esempio: 8-QAM

[picture:702:a_8qam:Andamento del segnale di un segnale 8-QAM, per simbolo con ampiezza ($\num{0,5}$ o $\num{1}$), posizione di fase e sequenza di bit a 3 cifre]

* $\num{8}$ simboli diversi
* Ogni simbolo ha una specifica *ampiezza* e posizione di *fase*
* $\num{8}$ simboli → $\num{3}$ *bit per simbolo*

<note>
La figura mostra un segnale 8-QAM nel dominio del tempo.

A ogni simbolo è assegnata, tramite il mapping, una sequenza di bit a tre cifre. Poiché esistono otto simboli diversi, con ogni simbolo possono essere trasmessi tre bit.
</note>

---
## Esempio: 16-QAM

<left>
[picture:1061:a_16qam:Diagramma I/Q per un mapping 16-QAM]
</left>
<right>
* $\num{16}$ diversi punti del *segnale*
* Ogni punto corrisponde a una coppia di valori $(I,Q)$
* Da ciò risultano diverse *ampiezze* e posizioni di *fase*
* $\num{16}$ simboli → $\num{4}$ *bit per simbolo*
</right>

<note>
Il diagramma di costellazione permette di vedere particolarmente bene come la QAM genera molti simboli diversi.

Nella 16-QAM ci sono 16 possibili punti del *segnale*. A ogni punto viene assegnata una combinazione di bit a quattro cifre.

La posizione di un punto è descritta dai due valori I e Q. Da questi, a loro volta, risultano l'*ampiezza* e la posizione di *fase* del *segnale* risultante.
</note>

---
[question:AE403]

---
## Come viene generato un segnale QAM?

Dopo aver conosciuto il diagramma di costellazione, sorge la domanda:

<fragment>
**Come fa un *trasmettitore* a generare un punto del *segnale* desiderato?**
</fragment>

<fragment>
A questo scopo può essere utilizzato un *modulatore I/Q*.
</fragment>

---
## Modulatore I/Q

<left>
[picture:196:a_iq_modulator:*Schema a blocchi* di un modulatore I/Q]
</left>
<right>
* Due *portanti* con la stessa *frequenza*
* Sfasamento di $\qty{90}{\degree}$
* Una *portante* viene pesata con il *segnale I*
* L'altra *portante* viene pesata con il *segnale Q*
* Successivamente, entrambi i *segnali* vengono sommati
</right>

<note>
Un modulatore I/Q lavora con due *portanti* sinusoidali della stessa *frequenza*. Le due *portanti* sono sfasate di 90 *gradi* l'una rispetto all'altra.

La prima viene pesata con il valore I e la seconda con il valore Q. Successivamente, entrambe le componenti del *segnale* vengono sommate.

A seconda della combinazione di I e Q, si genera così un *segnale* con una specifica *ampiezza* e posizione di *fase*.
</note>

---
## I e Q determinano ampiezza e fase

* Ogni punto del *segnale* nel diagramma di costellazione corrisponde a una coppia di valori $(I,Q)$
* Modificando I e Q cambiano
  * l'*ampiezza* e
  * la posizione di *fase*
  del *segnale* risultante

<fragment>
In questo modo il modulatore I/Q può generare qualsiasi punto desiderato del mapping.
</fragment>

<note>
Questo è il collegamento diretto tra il diagramma di costellazione e il *circuito* reale:

Le coordinate di un punto del *segnale* sono esattamente i valori I e Q con cui viene pilotato il modulatore I/Q.

Il diagramma di costellazione quindi non è solo una rappresentazione del *segnale*. Descrive immediatamente quali valori I e Q devono essere generati.
</note>

--- style="font-size: smaller;"

## Provare la modulazione I/Q

[include:applet_iq_169]

<note>
Con l'applet è possibile provare immediatamente l'effetto dei due valori I e Q.

Modificando I e Q, il punto del *segnale* si sposta nel diagramma di costellazione. Contemporaneamente si può osservare come cambiano l'*ampiezza* e la *fase* del *segnale* risultante.

In questo modo si può anche comprendere come un modulatore I/Q possa generare i diversi punti di un mapping QAM.
</note>

---

[question:AF632]

---

[question:AE404]

---

## I e Q dal software

* Un microcontrollore, processore di segnale o SDR calcola i valori per I e Q
* Per ogni simbolo viene determinata la corrispondente coppia di valori $(I,Q)$

<fragment>
Esempio 16-QAM:

* $\num{4}$ possibili valori I
* $\num{4}$ possibili valori Q
* $\num{4}\cdot\num{4}=\num{16}$ possibili punti del *segnale*
</fragment>

<note>
I valori I e Q non devono essere generati da un *circuito* analogico complicato.

In un sistema digitale, il software può semplicemente determinare per ogni simbolo da trasmettere i due valori numerici associati.

Con una 16-QAM, ad esempio, possono essere utilizzati rispettivamente quattro valori diversi per I e Q. Dalle combinazioni risultano complessivamente 16 punti del *segnale*.
</note>

---

## Dal valore numerico al segnale I/Q

* I e Q sono inizialmente presenti come *valori numerici digitali*
* I convertitori DA ne generano i *segnali* analogici I e Q
* Questi *segnali* pilotano il modulatore I/Q

<fragment>
Il mapping desiderato può quindi essere definito in gran parte in *software*.
</fragment>

<note>
Il software genera inizialmente valori numerici digitali per I e Q.

I convertitori DA li trasformano successivamente in tensioni analogiche, che possono essere inviate al modulatore I/Q.

In termini semplificati, il software deve quindi solo calcolare quale punto del diagramma di costellazione deve essere generato in quel momento.
</note>

---

## Software Defined Radio

* In un *Software Defined Radio (SDR)* una grande parte dell'elaborazione del *segnale* viene eseguita in software
* Il software calcola i *segnali* I e Q necessari
* L'hardware a radiofrequenza può rimanere lo stesso per molti diversi *metodi di modulazione*

<fragment>
Il *metodo di modulazione* è quindi determinato in gran parte dal *software*.
</fragment>

---

## Non solo modulazione digitale

Un modulatore I/Q può elaborare anche *segnali* I e Q che variano continuamente.

<fragment>
Ad esempio, possono essere generati:

* AM
* FM
* PM
* SSB
* PSK
* QAM
</fragment>

<note>
Il principio I/Q non è affatto limitato alla QAM o ad altri *metodi di modulazione* digitali.

Il software, invece di singoli valori fissi per simbolo, può generare anche andamenti continuamente variabili per I e Q.

Con AM, ad esempio, viene modificato principalmente il *valore assoluto* del vettore del *segnale*. Con PM viene modificato il suo angolo.

Anche la FM può essere generata tramite la *fase*: la *fase* viene modificata continuamente, dove la velocità della variazione di *fase* corrisponde alla *frequenza* istantanea.

Con *segnali* I e Q appropriati è inoltre possibile generare un *segnale* a banda laterale unica.
</note>

---

## Modulatore I/Q universale

* Lo stesso modulatore I/Q può generare molti diversi *metodi di modulazione*
* Solo gli andamenti di *I* e *Q* devono essere calcolati diversamente
* L'hardware RF può rimanere in gran parte invariato

<fragment>
Il modulatore I/Q è quindi, per così dire, il  
**«coltellino svizzero dei modulatori»**.
</fragment>

<note>
Proprio questa caratteristica rende la moderna tecnologia SDR così flessibile.

Invece di aver bisogno di un *circuito* modulatore separato per AM, FM, SSB, PSK o QAM, può essere utilizzato lo stesso hardware I/Q di base.

Il *metodo di modulazione* desiderato nasce dal fatto che il software calcola *segnali* I e Q diversi.
</note>
