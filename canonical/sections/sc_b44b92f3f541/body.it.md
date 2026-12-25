Osserviamo innanzitutto come è costruito un ricevitore. Nella figura [ref:aufbau_empfaenger_blockdiagramm], per semplificare, non scendiamo al livello dei singoli componenti, ma consideriamo blocchi che hanno una determinata funzione. Questa rappresentazione si chiama diagramma a blocchi. Serve nell'elettrotecnica per rappresentare apparecchi complessi in una panoramica semplificata. A tal fine si omettono dettagli non necessari per la comprensione dell'intero apparecchio.

<margin>
[picture:736:aufbau_empfaenger_blockdiagramm:Diagramma a blocchi di un semplice ricevitore]
</margin>

<indepth>
Il ricevitore qui rappresentato è chiamato ricevitore a conversione diretta. Il nome deriva dal fatto che il segnale captato dall'antenna non viene modificato nella sua frequenza fino al demodulatore.
</indepth>

---

Consideriamo i singoli blocchi del ricevitore in dettaglio, in ordine da sinistra a destra:

1. Antenna: L'antenna capta una moltitudine di onde radio e le trasmette come oscillazioni elettriche.
2. Filtro passa-banda: Per filtrare il segnale desiderato, segue un filtro passa-banda. Questo lascia passare solo la banda di frequenza desiderata e blocca tutte le altre frequenze indesiderate.
3. Amplificatore ad alta frequenza: Segue poi un amplificatore, che amplifica il segnale filtrato. Si tratta di un amplificatore ad alta frequenza (amplificatore ad alta frequenza), poiché il segnale ha un'alta frequenza, ad esempio $\qty{144,3}{\mega\hertz}$.
4. Demodulatore: Il segnale amplificato viene ulteriormente elaborato dal demodulatore. La demodulazione è la controparte della modulazione. Mentre nella modulazione un segnale (ad esempio un segnale vocale) viene modulato su una portante ad alta frequenza, nella demodulazione avviene il contrario: dalla portante ad alta frequenza modulata si recupera il segnale originale. Abbiamo quindi, ad esempio, di nuovo il segnale vocale che è stato pronunciato nel microfono al trasmettitore. Si parla anche di segnale a bassa frequenza, in breve segnale BF, poiché ha frequenze relativamente basse, ad esempio per un segnale vocale frequenze inferiori a $\qty{20}{\kilo\hertz}$.
5. Amplificatore BF: Il segnale demodulato viene quindi amplificato. Questa volta si tratta di un amplificatore a bassa frequenza (amplificatore BF) per amplificare il segnale per l'altoparlante. Il simbolo per l'amplificatore BF è lo stesso di quello per l'amplificatore ad alta frequenza.
6. Altoparlante: Il segnale viene ora convertito dall'altoparlante da un'oscillazione elettrica in un'onda sonora e quindi reso nuovamente udibile.

<indepth>
Nel *filtro passa-banda* le due onde barrate simboleggiano che le frequenze sopra e sotto la banda di frequenza desiderata vengono bloccate. L'onda centrale indica che la banda di frequenza desiderata viene fatta passare.
</indepth>

<indepth>
Il *demodulatore* è rappresentato dal simbolo di circuito del diodo, il componente più importante di molti demodulatori. Il funzionamento di un diodo lo abbiamo già conosciuto nella sezione [sec:diode_1].
</indepth>

[question:NF201]

A seconda di come è esattamente costruito, un ricevitore ha caratteristiche diverse. Una caratteristica importante è la sensibilità. Con questo si intende la capacità del ricevitore di ricevere segnali deboli. Più sensibile è un ricevitore, più segnali deboli può ricevere.

[question:NF303]
