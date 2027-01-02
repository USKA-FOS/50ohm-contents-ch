Le tensioni possono essere determinate con uno strumento di misura. È molto importante impostare correttamente lo strumento e misurare nei punti giusti. Altrimenti si ottengono valori errati o lo strumento viene danneggiato. Se è impostato per errore sulla misura della corrente, può verificarsi addirittura un pericoloso cortocircuito. Le tensioni si misurano con un voltmetro. Poiché le tensioni si misurano in *volt* ($\unit{V}$), il simbolo circuitale per un voltmetro è un cerchio con una V, come mostrato nella figura [ref:n_messgeraete_symbol_spannungsmessgerät].

<margin>
[picture:625:n_messgeraete_symbol_spannungsmessgerät:Simbolo circuitale del voltmetro]
</margin>

---

Una tensione si misura sempre tra due punti. Se si vuole misurare la tensione presente su un componente, si collega lo strumento in parallelo a quel componente. Ciò significa che uno dei punti di misura è su un lato del componente e l'altro punto di misura sull'altro lato del componente. Se ad esempio si vuole misurare la tensione di una batteria, lo strumento deve essere collegato direttamente al polo positivo e al polo negativo della batteria, come mostrato nella figura [ref:n_messgeraete_spannungsmessung].

<margin>
[picture:620:n_messgeraete_spannungsmessung:Misura della tensione]
</margin>

<margin>
[photo:11:n_messgeraete_multimeter:Multimetro]
</margin>
  
<webtip>
Per le misurazioni si usa solitamente un multimetro. È uno strumento combinato per misurare tensioni, correnti e anche altre grandezze come ad esempio le resistenze. Se si vuole misurare qualcosa in un circuito, bisogna prima essere chiari su quale grandezza si vuole effettivamente osservare, per poter impostare correttamente il multimetro.

Prima di iniziare a misurare, i due cavi di misura devono essere collegati allo strumento. Anche se sembra semplice, bisogna fare attenzione. Di solito i multimetri hanno tre o addirittura quattro connettori per i cavi di misura. Il connettore comune, in cui va sicuramente un cavo di misura, è solitamente contrassegnato con «COM» (inglese «common»). Qui si collega tipicamente il cavo di misura nero. Quello rosso, per la misura della tensione, va nel connettore solitamente contrassegnato con «V».

Per misurare le tensioni, sul misuratore deve essere selezionata la misura della tensione. Se si vuole misurare la tensione alternata, su molti multimetri si seleziona «V ~», mentre per la tensione continua «V =».

La maggior parte dei multimetri dispone di diverse portate di misura per tensioni piccole e grandi. Poiché prima della misurazione di solito non è chiaro quale ordine di grandezza ci si aspetta, all'inizio si dovrebbe sempre scegliere la portata di misura più ampia possibile, per non danneggiare lo strumento. A seconda del valore misurato visualizzato, si passa successivamente a una portata per valori più piccoli.

Se si confonde la misura della corrente con quella della tensione o si supera l'impostazione della portata, lo strumento di misura può subire danni. Prima della misurazione si dovrebbe inoltre pensare a ciò che abbiamo imparato sui pericoli della corrente elettrica: tensioni alternate superiori a $\qty{50}{\volt}$ e tensioni continue superiori a $\qty{120}{\volt}$ possono essere pericolose per la vita!
</webtip>


[question:NI101]
[question:NI103]

Come vedremo più in dettaglio nelle sezioni [sec:batterien_und_akkus] e [sec:akku], è possibile collegare più batterie in serie per ottenere una tensione più elevata. A tale scopo, il polo positivo di una batteria viene collegato al polo negativo dell'altra batteria. Le due tensioni singole delle batterie si sommano. Se invece si collegano due batterie in serie in modo che poli uguali siano collegati tra loro, le tensioni si sottraggono. Se entrambe le batterie hanno la stessa tensione, non si misurerà alcuna tensione, cioè $\qty{0}{\volt}$.


[question:NB205]


[question:NB206]

