Finora abbiamo conosciuto ASK e PSK. Per entrambi i metodi sembra inizialmente ovvio scegliere il numero di simboli il più grande possibile, in modo da poter trasmettere quante più informazioni possibili per simbolo. Tuttavia, un ricevitore deve ad esempio essere in grado di distinguere tra molte ampiezze diverse. Pertanto, il metodo diventa più suscettibile alle interferenze.

Per mitigare questo problema, si può ricorrere a un trucco: invece di modificare solo un parametro (ad esempio l'ampiezza), per simbolo vengono modificati due parametri, cioè l'ampiezza e la fase. Un simbolo corrisponde quindi a una combinazione di una certa ampiezza con una certa posizione di fase. In questo modo, nonostante un numero ridotto di ampiezze e posizioni di fase diverse, si ottiene comunque un numero maggiore di simboli. A parità di velocità di simbolo, è quindi possibile trasmettere più bit al secondo. Questo metodo è chiamato *modulazione di ampiezza in quadratura* (QAM).

La figura [ref:a_8qam] mostra un segnale 8-QAM nel corso del tempo. Ogni simbolo ha una certa ampiezza, una certa posizione di fase e una sequenza di 3 bit, definita dal mapping. Con ogni simbolo possono quindi essere trasmessi tre bit. La figura [ref:a_16qam] mostra un mapping 16-QAM nel diagramma di costellazione. Ogni simbolo corrisponde a una combinazione di una certa ampiezza e una certa posizione di fase. Con ogni simbolo possono quindi essere trasmessi quattro bit.

<margin>
[picture:702:a_8qam:Andamento temporale di un segnale 8-QAM, per simbolo con ampiezza ($\num{0,5}$ rispettivamente $\num{1}$), posizione di fase e sequenza di 3 bit]
[picture:1061:a_16qam:Diagramma I/Q per un mapping 16-QAM]
</margin>

[question:AE403]

---

Dopo aver conosciuto la rappresentazione I/Q, il diagramma di costellazione e la modulazione di ampiezza in quadratura, sorge la domanda su come un tale segnale possa essere generato tecnicamente. A questo scopo può essere utilizzato un cosiddetto *modulatore I/Q*.

Un modulatore I/Q lavora con due portanti della stessa frequenza, che sono sfasate di $\qty{90}{\degree}$ l'una rispetto all'altra. La prima portante viene ponderata con il segnale I e la portante sfasata di $\qty{90}{\degree}$ con il segnale Q. La figura [ref:a_iq_modulator] mostra lo schema a blocchi di un modulatore I/Q.

Successivamente, le due portanti modulate vengono sommate. A seconda dei valori che I e Q possiedono, si ottiene così un segnale con una certa ampiezza e posizione di fase. Variando i valori di I e Q, possono quindi cambiare sia l'ampiezza che la fase del segnale risultante.

<margin>
[picture:196:a_iq_modulator:Schema a blocchi di un modulatore I/Q]
</margin>

<webonly>
<indepth>
Il tutto può essere facilmente descritto matematicamente. Per la somma di una portante coseno con un'altra portante coseno sfasata di $\qty{90}{\degree}$ vale la seguente relazione:

$ I(t)\cdot \cos\left(\omega t\right) + Q(t)\cdot \cos\left(\omega t + \qty{90}{\degree}\right)=A \cdot \cos\left(\omega t+\phi\right) $

Si ottiene quindi un nuovo segnale coseno con un'ampiezza di

$A=\sqrt{I(t)^2 + Q(t)^2}$ 

e uno sfasamento di 

$ \phi = \operatorname{atan2}\left(Q(t),I(t)\right)$

[include:applet_iq]
</indepth>
</webonly>

[question:AF632]
[question:AE404]

In un sistema digitale, i valori per I e Q possono essere generati molto facilmente in software. Ad esempio, un microcontrollore, processore di segnale o SDR assegna a ogni simbolo da trasmettere due valori numerici per I e Q. Un punto del segnale nel diagramma di costellazione corrisponde quindi direttamente a una coppia di valori $(I,Q)$.

In una 16-QAM, ad esempio, potrebbero essere utilizzati per I e Q rispettivamente quattro valori diversi. Dalla loro combinazione si ottengono i $\num{16}$ diversi punti del segnale. Il software deve semplicemente emettere per ogni simbolo i valori I e Q appartenenti al punto del segnale desiderato.

I valori numerici inizialmente digitali per I e Q possono poi essere convertiti in tensioni analogiche con due convertitori D/A e forniti al modulatore I/Q. In questo modo, praticamente qualsiasi punto desiderato nel diagramma di costellazione può essere generato via software. I moderni *Software Defined Radios* (SDR) utilizzano proprio questo principio: una grande parte della modulazione non è più determinata da circuiti analogici cablati in modo fisso, ma dal calcolo dei segnali I e Q in software.

---

Un modulatore I/Q non è affatto limitato a metodi di modulazione digitale come QPSK o QAM. Invece di singoli valori fissi per I e Q, il software può anche calcolare andamenti di segnale continuamente variabili per I e Q. In questo modo è possibile generare anche metodi di modulazione analogici.

In una modulazione di ampiezza, ad esempio, viene modificata la lunghezza del vettore segnale risultante. In una modulazione di fase viene modificato il suo angolo. Anche in una modulazione di frequenza la fase del vettore segnale viene modificata continuamente, dove la velocità di questo cambiamento di fase determina la frequenza istantanea. Con due segnali I e Q generati in modo appropriato è inoltre possibile generare un segnale a banda laterale unica (SSB).

Con lo stesso modulatore I/Q è quindi possibile generare, tra l'altro, AM, FM, PM, SSB, PSK e QAM. Solo i segnali I e Q devono essere calcolati diversamente ogni volta. 

Il modulatore I/Q è in un certo senso il «coltello svizzero dei modulatori». Questo è allo stesso tempo un motivo essenziale per la grande flessibilità della moderna tecnologia SDR: il metodo di modulazione utilizzato è determinato in gran parte dal software, mentre l'hardware a radiofrequenza può rimanere ampiamente invariato.
