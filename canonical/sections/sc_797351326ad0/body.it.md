Nella sezione [sec:detektorempfänger] abbiamo conosciuto il ricevitore più semplice. Si tratta di un cosiddetto ricevitore a conversione diretta. Nel ricevitore a conversione diretta, come mostrato nella figura [ref:e_geradeausempfänger], il segnale dopo la ricezione ed eventuale amplificazione viene solo demodulato. Questo concetto di ricevitore ha però lo svantaggio di una scarsa selettività (trennschärfe). Per migliorare ciò, si potrebbe combinare il blocco filtro d'ingresso (2) con più filtri per aumentare la selettività. Ma allora, cambiando la frequenza di ricezione, tutti questi filtri dovrebbero essere adattati e ciò è molto laborioso. Per questo motivo è stato sviluppato il *ricevitore supereterodina* (cfr. figura [ref:ueberlagerungsempfaenger_einfachsuper]), chiamato nel linguaggio tecnico anche *superheterodyn* o *superhet*.

<margin>
[picture:736:e_geradeausempfänger:Ricevitore a conversione diretta]
</margin>

<margin>
[picture:803:ueberlagerungsempfaenger_einfachsuper:Ricevitore supereterodina con amplificatori]
</margin>

---

L'idea del ricevitore supereterodina è tanto semplice quanto geniale. Invece di filtri sintonizzabili, viene impiegato un oscillatore variabile (VFO, dall'inglese Variable Frequency Oscillator), con il cui aiuto il segnale ricevuto viene dapprima convertito a una frequenza fissa, la cosiddetta frequenza intermedia $f_z$ (spesso chiamata anche IF). Per questa frequenza intermedia fissa si possono realizzare filtri molto selettivi e di alta qualità. La figura [ref:ueberlagerungsempfaenger_einfachsuper_filter] illustra questo principio.

<margin>
[picture:913:ueberlagerungsempfaenger_einfachsuper_filter:Ricevitore supereterodina con filtri]
</margin>

Il filtro d'ingresso lascia passare inizialmente solo la banda di frequenza desiderata, ad esempio la banda delle onde corte. Successivamente un mixer converte il segnale d'ingresso insieme alla frequenza del VFO nella frequenza intermedia costante, per esempio su $\qty{455}{\kilo\hertz}$. Nell'esempio concreto, il VFO può essere regolato tra $\qty{3,455}{\mega\hertz}$ e $\qty{30,455}{\mega\hertz}$ per poter convertire in basso l'intera gamma delle onde corte. Il vantaggio decisivo del ricevitore supereterodina rispetto al ricevitore a conversione diretta risiede proprio in questa frequenza intermedia costante: la filtrazione del segnale può essere ottimizzata per una frequenza fissa, ottenendo così una selettività, cioè una trennschärfe, molto elevata.

---

Poiché i filtri non devono essere sintonizzabili, possono essere ottimizzati specificamente per larghezza di banda e pendenza del fronte, ad esempio utilizzando filtri al quarzo, ceramici o digitali. Così, ad esempio, per la trasmissione vocale (SSB) si possono impiegare filtri con una larghezza di banda di circa $\qty{2,4}{\kilo\hertz}$ e per la telegrafia (CW) filtri a banda stretta di circa $\qty{300}{\hertz}$. Anche per altre modalità di trasmissione come AM, FM o modi digitali si possono utilizzare filtri adattati di conseguenza.

Con questo concetto, il ricevitore supereterodina raggiunge una selettività nettamente superiore rispetto al ricevitore a conversione diretta. Un ulteriore vantaggio è che tutti i moduli successivi lavorano sempre con la stessa frequenza intermedia e quindi anch'essi non devono essere realizzati sintonizzabili, il che semplifica la struttura e migliora la qualità di ricezione.

[question:EF102]

I ricevitori supereterodina possono operare con una o più frequenze intermedie. Nel caso più semplice si tratta di un ricevitore a conversione diretta, in cui la frequenza intermedia è la frequenza BF desiderata. A questo scopo, la frequenza dell’oscillatore deve essere molto vicina alla frequenza di ricezione.

[question:EF208]

Un ricevitore supereterodina ha però anche alcuni svantaggi, in particolare la comparsa delle cosiddette frequenze immagine. Questa problematica nonché concetti di ricevitore avanzati come il supereterodina multiplo con più frequenze intermedie li tratteremo più in dettaglio solo nella sezione [sec:doppelueberlagerungsempfaenger_doppelsuper].

<indepth>
L'inventore del ricevitore supereterodina non può essere identificato con certezza. Ciò è dovuto, tra l'altro, al fatto che il suo sviluppo risale al periodo della Prima Guerra Mondiale, durante il quale tutte le parti belligeranti coinvolte lavorarono intensamente al miglioramento della tecnica radio e radiotelegrafica. Indipendentemente l'uno dall'altro, intorno al 1918 diversi ricercatori si occuparono di questo principio di funzionamento, tra cui Edwin Armstrong negli USA, Lucien Lévy in Francia e Walter Schottky in Germania.
  
Il termine eterodina o supereterodina è una parola di nuova formazione. È composto dal latino super («sopra») e dalle parole greche hetero («diverso») e dynamis («forza» o «effetto»). Il nome descrive il principio di funzionamento fondamentale del ricevitore supereterodina: la miscelazione di due segnali di frequenza diversa per generare una nuova frequenza.
</indepth>
