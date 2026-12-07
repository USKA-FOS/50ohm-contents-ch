Nella modulazione di ampiezza (AM) e nella SSB, l'informazione da trasmettere viene trasmessa attraverso una variazione dell'ampiezza della portante a radiofrequenza. Nel capitolo [sec:fm] abbiamo già appreso che nella modulazione di frequenza (FM) l'ampiezza della portante rimane invece costante - l'informazione viene qui trasmessa attraverso una variazione della frequenza istantanea della portante.

La figura [ref:e_frequenzmodulation_t] mostra l'andamento temporale di un segnale FM con ampiezza costante. Un segnale FM è quindi riconoscibile dal fatto che l'ampiezza della portante rimane (idealizzata) costante, mentre la sua frequenza istantanea cambia continuamente in dipendenza dal segnale di modulazione.

<margin>
[picture:906:e_frequenzmodulation_t:Andamento temporale di un segnale FM]
</margin>

[question:EE301]

---

La figura [ref:e_frequenzmodulation_frequenzhub] mostra ad esempio un segnale sinusoidale BF che causa una corrispondente deviazione di frequenza (deviazione di frequenza portante) di una portante a radiofrequenza nello spettro. Ciò significa che in un segnale FM, l'informazione sul volume viene trasmessa attraverso la *deviazione della frequenza portante (deviazione di frequenza portante)*. Un segnale BF più forte porterebbe a una maggiore deviazione della frequenza portante e quindi a una maggiore larghezza di banda del segnale FM.

<margin>
[picture:827:e_frequenzmodulation_frequenzhub:Deviazione della portante nella modulazione di frequenza]
</margin>

<indepth>
La larghezza di banda occupata di un'emissione FM è determinata dalla deviazione e dalla massima frequenza di modulazione. In prima approssimazione, per piccole deviazioni e basse frequenze di modulazione, può essere applicata la *formula di Carson*. Essa indica in quale larghezza di banda si trova il $\qty{99}{\percent}$ della potenza di trasmissione.

$B\approx2 \cdot \left(\Delta f_{\textrm{T}} + f_{\textrm{mod max}} \right)$
  
Questo argomento sarà discusso più in dettaglio in [sec:fm_3].
</indepth>

[question:EE306]
[question:EE304]

Per rispettare i requisiti legali riguardanti la larghezza di banda occupata di un segnale FM, nei trasmettitori FM il segnale del microfono viene prima limitato in ampiezza (da un amplificatore limitatore) e successivamente modulato sulla portante tramite FM. In questo caso, la deviazione di frequenza del modulatore alla massima escursione del volume è fissata o regolabile tramite un regolatore di deviazione.

[question:EE305]

I segnali FM, poiché l'informazione modulata non è contenuta nell'ampiezza ma solo nella frequenza, sono relativamente insensibili ai disturbi di ampiezza (ad esempio causati da fulmini, impianti di accensione, motori) rispetto ad AM o SSB. Ciò comporta vantaggi in termini di suscettibilità ai disturbi, specialmente durante l'operazione in veicoli a motore e in ambienti disturbati.

[question:EE302]
[question:EE303]
