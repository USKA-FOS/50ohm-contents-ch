Con l'aiuto di un mixer, una determinata frequenza (o una banda di frequenza con una larghezza di banda definita) può essere convertita in una frequenza più alta o più bassa. A questo scopo, i segnali vengono moltiplicati tra loro.

%  #21 attenzione: formula mancante nella raccolta di formule
%ARK: Per rispondere alle domande d'esame è sufficiente la formula della raccolta di formule

<indepth>
Una moltiplicazione di segnali nel dominio del tempo porta a un'addizione (o sottrazione) nel dominio della frequenza. Questa relazione può essere spiegata chiaramente con la seguente identità trigonometrica (leggermente semplificata, i fattori $2\pi\cdot t$ sono stati omessi per chiarezza):

$\sin(f_1)\cdot\sin(f_2) = \frac{1}{2}\left(\cos(f_1-f_2)-\cos(f_1+f_2)\right)$

Se due segnali sinusoidali vengono moltiplicati tra loro – uno con frequenza $f_1$ e uno con frequenza $f_2$ – nel dominio della frequenza si generano due nuovi segnali cosinusoidali (che non sono altro che un seno sfasato). Questi si trovano alle frequenze $f_1 - f_2$ e $f_1 + f_2$. Si può immaginare che una componente di frequenza venga spostata verso il basso e un'altra verso l'alto. È proprio questo principio che il mixer sfrutta.

Per rispondere alle domande d'esame è sufficiente la conclusione tratta dall'identità trigonometrica sopra, cioè la formula della raccolta di formule:

$f_\text{z}=|f_\text{e}\pm f_\text{o}|$

Nell'elaborazione digitale dei segnali impareremo poi che il mixing corrisponde a una moltiplicazione di due segnali.

In questo caso si generano fondamentalmente sempre due componenti di frequenza. Nella pratica, tuttavia, di solito è desiderata solo una di esse, motivo per cui dopo il mixer vengono utilizzati filtri appropriati per selezionare il prodotto di mixing desiderato. Più precisamente, nella formazione della differenza possono anche apparire frequenze negative, motivo per cui in generale si considera il valore assoluto $| f_1 \pm f_2 |$.
</indepth>

---

Un mixer utilizza componenti non lineari, ad esempio diodi, per moltiplicare i segnali tra loro. In questo modo si generano i cosiddetti prodotti di mixing, le cui frequenze corrispondono matematicamente alla somma e alla differenza delle frequenze dei segnali di ingresso.

A causa di questa proprietà, i mixer vengono utilizzati in modo mirato per convertire i segnali in altre bande di frequenza desiderate – ad esempio per l'up-conversion o down-conversion nei trasmettitori e nei ricevitori. Negli schemi a blocchi, un mixer, come mostrato nella figura [ref:e_mischer], è rappresentato da un cerchio con un segno di moltiplicazione, che indica l'effetto moltiplicativo di questo modulo.

<margin>
[picture:903:e_mischer:Mixer]
</margin>

---

Le frequenze generate a un'uscita di un mixer consistono principalmente nei due prodotti di mixing dei segnali applicati $f_\text{e}$, il segnale di ingresso, e $f_\text{o}$ il segnale proveniente da un oscillatore. In questo caso si ottengono due prodotti di mixing desiderati come somma e valore assoluto della differenza dei segnali applicati:

$f_\text{z}=|f_\text{e}\pm f_\text{o}|$

A causa del $\pm$ è necessario fare una distinzione di casi: si ottiene quindi $f_\text{z1} = f_\text{e}+f_\text{o}$ e $f_\text{z2}=|f_\text{e}-f_\text{o}|$.

Le barre del valore assoluto $|x|$ significano che si considera solo il valore numerico senza segno. Se $x$ è negativo, viene reso positivo. Se $x$ è già positivo, rimane invariato.

Normalmente, solo uno dei prodotti di mixing desiderati viene utilizzato per l'ulteriore elaborazione del segnale. L'altro prodotto di mixing (così come eventuali altri prodotti di mixing indesiderati - vedi approfondimento) devono poi essere rimossi dalla miscela di segnali mediante filtraggio.

<indepth>
Un mixer reale genera, oltre ai prodotti di mixing desiderati, anche prodotti di mixing di ordine superiore come ad esempio $2 * f_\text{in1} + f_\text{in2}$ ecc. I prodotti di mixing di ordine superiore verranno ripresi nella sezione [sec:intermodulation_kreuzmodulation]. Questi prodotti di mixing indesiderati devono anch'essi essere successivamente rimossi mediante filtri appropriati. Anche le due frequenze di ingresso nei mixer reali non sono completamente soppresse nel loro segnale di uscita e devono essere considerate nell'ulteriore elaborazione del segnale. Utilizzando un mixer bilanciato ad anello (balance-mixer), i due segnali di ingresso possono essere soppressi molto fortemente nel segnale di uscita, motivo per cui questo tipo di mixer viene spesso utilizzato.
</indepth>

[question:EF201]

In questa domanda dobbiamo semplicemente sommare e sottrarre una volta la frequenza dell’oscillatore, facendo attenzione al valore assoluto.

$f_\text{z1} = f_\text{e}+f_\text{o} = \qty{21}{\mega\hertz} + \qty{31,7}{\mega\hertz} = \qty{52,7}{\mega\hertz}$

$f_\text{z2}=|f_\text{e}-f_\text{o}| =|\qty{21}{\mega\hertz} - \qty{31,7}{\mega\hertz}| = |\qty{-10,7}{\mega\hertz}| = \qty{10,7}{\mega\hertz}$

Le domande seguenti funzionano secondo lo stesso principio.

[question:EF202]
[question:EF203]
[question:EF204]
[question:EF205]

Poiché nei mixer vengono generate frequenze molto diverse attraverso il processo di mixing, *gli stadi miscelatori devono essere sempre ben schermati*, in modo che da questi non avvenga alcuna irradiazione verso altri stadi o dispositivi e soprattutto non vengano disturbati altri servizi di radiocomunicazione!

[question:EF206]
