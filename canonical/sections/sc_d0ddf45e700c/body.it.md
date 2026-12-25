Una tecnica nota da decenni trova da qualche tempo un'applicazione crescente nel radioamatoriale: la *modulazione polare* [index:Polarmodulation].

Non ci sono domande d'esame su questo argomento. Ma la modulazione polare è una tecnica interessante che in futuro sarà sempre più utilizzata nelle apparecchiature radioamatoriali. Pertanto, viene qui brevemente presentata, come uno sguardo oltre i confini. Chi vuole studiare miratamente solo la materia d'esame può tranquillamente saltare questo argomento.

La modulazione polare si basa sull'osservazione di ciò che accade quando si ingrandisce temporalmente un segnale qualsiasi di banda relativamente stretta: il singolo treno d'onde appare come un'onda sinusoidale.

Questa onda sinusoidale è definita da pochi numeri, ovvero frequenza, fase e ampiezza. Dove frequenza e fase sono accoppiate: chi inizia con una certa frequenza fondamentale, ma poi sposta ripetutamente la fase nella stessa direzione ad ogni treno d'onde, arriva a una frequenza diversa, spostata.

Da queste considerazioni deriva la tecnica della *modulazione polare*. Con essa possono essere generati segnali qualsiasi di banda relativamente stretta, ad esempio segnali SSB. A tal fine, partendo da una frequenza fondamentale, devono essere controllabili simultaneamente solo la fase e l'ampiezza del segnale.

La figura [ref:polar_modulator] mostra lo schema a blocchi con cui questa idea viene solitamente realizzata oggi. In esso, le due componenti del segnale $I(t)$ e $Q(t)$ (come descritte nella sezione
[sec:iq_verfahren]) vengono convertite nell'ampiezza istantanea $A(t)$ e nella fase istantanea $\varphi(t)$:

$A(t)=\sqrt{I^2(t)+Q^2(t)}$

$\varphi(t)=\operatorname{atan2}\left(Q(t),I(t)\right)$

L'informazione di fase $\varphi(t)$ modula successivamente una portante RF con ampiezza inizialmente costante. Il segnale risultante, ancora di ampiezza costante, contiene quindi già la completa informazione di fase. Può essere amplificato da uno stadio finale particolarmente efficiente, ad esempio un amplificatore di classe E. Tali stadi finali raggiungono in pratica spesso rendimenti superiori a $\qtyrange{80}{90}{\percent}$.

Ma come entra in gioco la modulazione di ampiezza? Semplicemente manipolando di conseguenza la tensione di alimentazione dello stadio finale. Su di essa viene impressa l'informazione di ampiezza $A(t)$ tramite un amplificatore d'inviluppo. In questo modo l'ampiezza d'uscita cambia in base all'ampiezza necessaria in quel momento, ottenendo l'inviluppo desiderato. All'uscita si ricrea il segnale completo modulato in ampiezza e fase:

$s(t)=A(t)\cos\left(\omega_\mathrm{T}t+\varphi(t)\right)$

Affinché il segnale rimanga il meno distorto possibile, il percorso dell'ampiezza e quello della fase devono essere temporalmente perfettamente sincronizzati.

Per l'amplificatore d'inviluppo è sufficiente un amplificatore BF relativamente lento. Quale banda di frequenza debba coprire dipende dalla larghezza di banda del segnale da generare. Per mantenere alto il rendimento, qui viene solitamente utilizzata la tecnologia degli alimentatori a commutazione (amplificatore BF di classe D).

Grazie all'alto rendimento, poca potenza elettrica viene convertita in calore. Ciò risparmia energia, riduce la necessità di raffreddamento e consente apparecchi radio più piccoli e leggeri senza grandi dissipatori metallici e con transistor finali più economici. La modulazione polare è particolarmente adatta per apparecchi radio QRP alimentati a batteria, ma è utilizzata anche in trasmettitori-ricevitori commerciali più potenti.

<indepth>
Nel radioamatoriale, la tecnica fu impiegata per la prima volta negli anni '70 con il nome «HELAPS» sul satellite AO-7. Allora tutto veniva realizzato con mezzi analogici. Oggi l'amplificatore d'inviluppo e lo stadio finale sono ancora classicamente analogici, il resto del lavoro viene svolto da algoritmi SDR. CPU potenti, che svolgono senza problemi i compiti richiesti, oggi costano meno di una pizza.
</indepth>

<margin>
[picture:1117:polar_modulator:Schema a blocchi di un modulatore polare]
</margin>
