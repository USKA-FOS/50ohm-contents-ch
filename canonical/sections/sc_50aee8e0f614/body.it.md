Con l'aiuto di un mixer, una determinata frequenza (o una banda di frequenza con una larghezza di banda definita) può essere convertita in una frequenza più alta o più bassa. A questo scopo, i segnali vengono moltiplicati tra loro.

% #21 notare che la formula manca nella raccolta di formule
%ARK: Per rispondere alle domande d'esame è sufficiente la formula della raccolta di formule

<indepth>
Una moltiplicazione di segnali nel dominio del tempo porta a un'addizione (rispettivamente sottrazione) nel dominio della frequenza. Questa relazione può essere spiegata chiaramente con la seguente identità trigonometrica (leggermente semplificata, i fattori $2\pi\cdot t$ sono stati omessi per chiarezza):

$\sin(f_1)\cdot\sin(f_2) = \frac{1}{2}\left(\cos(f_1-f_2)-\cos(f_1+f_2)\right)$

Se due segnali sinusoidali vengono moltiplicati tra loro – uno con frequenza $f_1$ e uno con frequenza $f_2$ – nel dominio della frequenza si generano due nuovi segnali coseno (che non sono altro che un seno sfasato). Questi si trovano alle frequenze $f_1 - f_2$ e $f_1 + f_2$. Si può immaginare che una componente di frequenza venga spostata verso il basso e un'altra verso l'alto. È proprio questo principio che il mixer sfrutta.

Per rispondere alle domande d'esame è sufficiente la conclusione della suddetta identità trigonometrica, ovvero la formula della raccolta di formule:

$f_\text{z}=|f_\text{e}\pm f_\text{o}|$

Nell'elaborazione digitale dei segnali impareremo poi che il mixing corrisponde a una moltiplicazione di due segnali.

In linea di principio, si generano sempre due componenti di frequenza. Nella pratica, tuttavia, di solito è desiderata solo una di esse, motivo per cui dopo il mixer vengono utilizzati filtri appropriati per selezionare il prodotto di miscelazione desiderato. In senso stretto, nella formazione della differenza possono anche apparire frequenze negative, motivo per cui in generale si considera il valore assoluto $| f_1 \pm f_2 |$.
</indepth>

---

Un mixer utilizza componenti non lineari, ad esempio diodi, per moltiplicare i segnali tra loro. In questo modo si generano i cosiddetti prodotti di miscelazione, le cui frequenze corrispondono matematicamente alla somma e alla differenza delle frequenze dei segnali di ingresso.

A causa di questa proprietà, i mixer vengono utilizzati in modo mirato per convertire i segnali in altre bande di frequenza desiderate – ad esempio per l'up-conversion o il down-conversion in trasmettitori e ricevitori. Negli schemi a blocchi, un mixer, come mostrato nella figura [ref:e_mischer], è simboleggiato da un cerchio con un segno di moltiplicazione, che indica l'effetto moltiplicativo di questo modulo.

<margin>
[picture:903:e_mischer:Mixer]
</margin>

---

Le frequenze generate a un'uscita di un mixer consistono principalmente nei due prodotti di miscelazione dei segnali applicati $f_\text{e}$, il segnale di ingresso, e $f_\text{o}$ il segnale proveniente da un oscillatore. Qui si ottengono due prodotti di miscelazione desiderati come somma e valore assoluto della differenza dei segnali applicati:

$f_\text{z}=|f_\text{e}\pm f_\text{o}|$

A causa del $\pm$ è necessaria una distinzione dei casi: si ottiene quindi $f_\text{z1} = f_\text{e}+f_\text{o}$ e $f_\text{z2}=|f_\text{e}-f_\text{o}|$.

Le barre del valore assoluto $|x|$ significano che si considera solo il valore numerico senza segno. Se $x$ è negativo, viene reso positivo. Se $x$ è già positivo, rimane invariato.

Normalmente, solo uno dei prodotti di miscelazione desiderati viene utilizzato per l'ulteriore elaborazione del segnale. L'altro prodotto di miscelazione (così come eventuali altri prodotti di miscelazione indesiderati - vedi approfondimento) devono successivamente essere rimossi dal miscuglio di segnali mediante filtraggio.

<indepth>
Un mixer reale genera, oltre ai prodotti di miscelazione desiderati, anche prodotti di miscelazione di ordine superiore, ad esempio $2 * f_\text{in1} + f_\text{in2}$ ecc. I prodotti di miscelazione di ordine superiore verranno ripresi nella sezione [sec:intermodulation_kreuzmodulation]. Anche questi prodotti di miscelazione indesiderati devono successivamente essere rimossi mediante filtri appropriati. Inoltre, le due frequenze di ingresso nei mixer reali non sono completamente soppresse nel loro segnale di uscita e devono essere considerate nell'ulteriore elaborazione del segnale. Utilizzando un mixer ad anello bilanciato (balance-mixer), i due segnali di ingresso possono essere soppressi molto fortemente nel segnale di uscita, motivo per cui questo tipo di mixer viene spesso utilizzato.
</indepth>

[question:EF201]

In questa domanda dobbiamo semplicemente sommare e sottrarre la frequenza dell'oscillatore una volta, facendo attenzione al valore assoluto.

$f_\text{z1} = f_\text{e}+f_\text{o} = \qty{21}{\mega\hertz} + \qty{31,7}{\mega\hertz} = \qty{52,7}{\mega\hertz}$

$f_\text{z2}=|f_\text{e}-f_\text{o}| =|\qty{21}{\mega\hertz} - \qty{31,7}{\mega\hertz}| = |\qty{-10,7}{\mega\hertz}| = \qty{10,7}{\mega\hertz}$

Le seguenti domande funzionano secondo lo stesso principio.

[question:EF202]
[question:EF203]
[question:EF204]
[question:EF205]

Poiché nei mixer vengono generate frequenze molto diverse attraverso il processo di miscelazione, *gli stadi di miscelazione devono essere sempre ben schermati*, in modo che da questi non possa avvenire alcuna irradiazione verso altri stadi o dispositivi e in particolare per non disturbare altri servizi di radiocomunicazione!

[question:EF206]
