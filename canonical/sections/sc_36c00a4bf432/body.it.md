A differenza della modulazione, che avviene sul lato del trasmettitore, la demodulazione dei segnali nel ricevitore fa sì che un segnale modulato venga ad esempio riconvertito in BF, diventando così udibile, o che si generi una sequenza di bit in una trasmissione digitale.

A seconda del tipo di modulazione utilizzato sul lato del trasmettitore, sul lato del ricevitore deve avvenire una corrispondente demodulazione. Per questo esistono diversi concetti di circuito che consentono la demodulazione. Come funziona la modulazione nel dominio digitale lo vedremo in un capitolo successivo. In questo capitolo ci occuperemo prima della demodulazione dei segnali analogici.

I segnali modulati in ampiezza (AM) sono i più semplici da demodulare.
I segnali AM possono essere demodulati utilizzando un cosiddetto rivelatore a inviluppo, come mostrato nella figura [ref:demodulator_huellkurvendemodulator_am]. A tal fine, il segnale ad alta frequenza viene prima selezionato in base alla frequenza di ricezione desiderata, ad esempio mediante un circuito oscillante accordato, e poi raddrizzato tramite un diodo. Un condensatore posto dopo il diodo viene caricato al valore di picco istantaneo del segnale e contemporaneamente scaricato attraverso una resistenza collegata in parallelo ad esso con una costante di tempo adeguata. Questa costante di tempo è significativamente maggiore della durata del periodo del segnale RF, ma significativamente minore della durata del periodo del segnale BF.

<margin>
[picture:141:demodulator_huellkurvendemodulator_am:Rivelatore a inviluppo per la demodulazione di segnali AM]
</margin>

[question:AD501]

Al punto X nella figura [ref:demodulator_huellkurvendemodulator_am_2] viene rappresentata ogni volta la tensione di picco raddrizzata del segnale RF, che tra i picchi del segnale RF diminuisce leggermente in base alla costante di tempo della resistenza collegata in parallelo al condensatore. L'inviluppo del segnale corrisponde quindi alla BF modulata, che a causa della costante di tempo del condensatore è sovrapposta a un segnale a dente di sega (frequenza portante), e corrisponde al segnale nella figura [ref:demodulator_huellkurvendemodulator_am_abbx]. Nelle successive fasi di elaborazione BF (non mostrate), i residui di questa frequenza portante vengono quindi filtrati, in modo che rimanga la BF pura come segnale di uscita (cfr. figura [ref:demodulator_huellkurvendemodulator_am_clean]).

<margin>
[picture:607:demodulator_huellkurvendemodulator_am_2:Rivelatore a inviluppo per la demodulazione di segnali AM con rappresentazione del segnale di ingresso IF, presente all'ingresso del demodulatore]
[picture:146:demodulator_huellkurvendemodulator_am_abbx:Segnale demodulato al punto X del rivelatore a inviluppo]
[picture:147:demodulator_huellkurvendemodulator_am_clean:Segnale filtrato all'uscita del rivelatore a inviluppo]
</margin>

[question:AD502]

---
<margin>
[picture:841:demodulator_flankendiskriminator:Circuito oscillante utilizzato come discriminatore di pendenza]

[picture:149:demodulator_flankendiskriminator_schaltung:Discriminatore di pendenza per FM]
</margin>

Un circuito molto simile al rivelatore a inviluppo menzionato prima può essere utilizzato per demodulare segnali FM.
Partendo dalla frequenza intermedia nel ricevitore FM, come mostrato nella figura [ref:demodulator_flankendiskriminator], il segnale entra in un circuito oscillante sintonizzato con la sua frequenza di risonanza $f_\text{res}$ leggermente al di sopra o al di sotto della frequenza IF $f_\text{IF}$. In questo modo, il segnale FM da demodulare si trova sul fianco della curva di risonanza del circuito oscillante e converte le variazioni di frequenza della FM in variazioni di ampiezza. Mediante il demodulatore AM posto successivamente, il segnale FM, ora convertito in un segnale AM, viene quindi demodulato e reso udibile. Questo circuito, mostrato nella figura [ref:demodulator_flankendiskriminator_schaltung], è chiamato discriminatore di pendenza.

[question:AD504]

---

I segnali modulati in FM possono essere demodulati anche utilizzando un PLL (Phase Locked Loop) (cfr. figura [ref:demodulator_pll]). In un PLL, un oscillatore controllato in tensione (VCO) viene accoppiato in modo inseguitore di frequenza a un segnale di ingresso tramite un anello ad aggancio di fase. Quando la frequenza del segnale di ingresso cambia (FM), la tensione di controllo del VCO segue la modulazione FM. Questa tensione di controllo corrisponde quindi esattamente alla modulazione del segnale FM e quindi alla BF modulata, e può essere prelevata dal PLL per un'ulteriore elaborazione.

<margin>
[picture:77:demodulator_pll:PLL per la demodulazione di segnali FM]
</margin>

[question:AD505]

---

Per demodulare segnali modulati in SSB, si utilizza un cosiddetto rivelatore a prodotto. Questo è essenzialmente un mixer ad anello, che abbiamo conosciuto in [sec:mischer_2], che utilizza come segnali di ingresso l'IF del ricevitore e un BFO (Beat Frequency Oscillator). Mediante la miscelazione (prodotto) di questi due segnali di ingresso, uno dei prodotti di miscelazione è il segnale BF desiderato, che può essere prelevato all'uscita per un'ulteriore elaborazione. Per la massima intelligibilità della BF demodulata, il BFO deve essere sintonizzato sulla frequenza della portante soppressa del segnale SSB.


<indepth>
[picture:153:demodulator_produktdetektor:Rivelatore a prodotto per la demodulazione di segnali SSB]
[picture:1125:a_produktdetektor_spannung:Esempio di tensioni al rivelatore a prodotto]

Per la demodulazione di un segnale SSB viene spesso impiegato un cosiddetto *rivelatore a prodotto*. Questo può essere realizzato ad esempio come mixer ad anello. Come segnali di ingresso riceve il segnale SSB sulla frequenza intermedia (IF) e il segnale di un *Beat Frequency Oscillator (BFO)*.

Il funzionamento può essere spiegato in modo semplificato con un mixer a commutazione. Il segnale del BFO commuta alternativamente il mixer ad anello in due stati. In modo semplificato, si può quindi immaginare il BFO come un segnale che commuta tra i valori $+1$ e $-1$, come mostrato nella traccia superiore della figura [ref:a_produktdetektor_spannung].

Il segnale IF viene così fatto passare alternativamente inalterato o invertito nella sua polarità. Nella rappresentazione semplificata, il segnale IF può quindi essere considerato come il prodotto del segnale BF e del segnale di commutazione del BFO:

$u_\mathrm{IF}(t)=u_\mathrm{BF}(t)\cdot s_\mathrm{BFO}(t)$

Nel rivelatore a prodotto, questo segnale viene nuovamente moltiplicato per il segnale del BFO:

$u_\mathrm{IF}(t)\cdot s_\mathrm{BFO}(t)=u_\mathrm{BF}(t)\cdot s_\mathrm{BFO}(t)\cdot s_\mathrm{BFO}(t)$

Poiché il segnale di commutazione del BFO semplificato assume solo i valori $+1$ e $-1$, vale:

$s_\mathrm{BFO}^2(t)=1$

Rimane così, come componente a bassa frequenza, il segnale BF originale:

$u_\mathrm{BF}(t)=u_\mathrm{IF}(t)\cdot s_\mathrm{BFO}(t)$

Oltre al segnale BF desiderato, durante il processo di miscelazione si generano ulteriori prodotti di miscelazione ad alta frequenza. Questi vengono soppressi all'uscita del rivelatore a prodotto da un filtro passa-basso.

Affinché il segnale BF originale venga recuperato con la corretta altezza tonale, la frequenza del BFO deve essere regolata in modo appropriato alla frequenza della portante soppressa del segnale SSB.
</indepth>

[question:AD506]

