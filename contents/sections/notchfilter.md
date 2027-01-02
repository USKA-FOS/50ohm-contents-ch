Un *filtro notch (filtro a intaglio)* è un filtro a banda molto stretta, progettato per sopprimere una specifica frequenza del segnale ricevuto. Ciò serve, ad esempio, per eliminare selettivamente una portante disturbante in una trasmissione, lasciando il resto della trasmissione quasi inalterato. I filtri notch possono essere realizzati sia nella banda BF che nella banda IF. I filtri nella banda IF hanno il vantaggio di sopprimere in modo più efficace segnali di disturbo particolarmente forti e di ridurne l'influenza sull'AGC.

[question:EF215]

<margin>
[picture:242:frequenzverlauf_notchfilter:Caratteristica di filtro di un filtro notch]
</margin>

---

La caratteristica di filtro di un filtro notch è progettata in modo che solo una stretta banda di frequenza sia fortemente soppressa. Ciò crea un intaglio nello spettro. Da qui il nome di filtro notch.

[question:EF216]

<tip>
Molti dispositivi moderni realizzano filtri notch utilizzando la tecnologia dei filtri digitali. Qui, spesso è possibile parametrizzare con precisione la larghezza di banda, la caratteristica del filtro e la frequenza. Un ulteriore vantaggio in questo contesto è rappresentato dai cosiddetti filtri auto-notch, che possono rilevare e sopprimere automaticamente componenti fisse della portante nel segnale BF.
</tip>