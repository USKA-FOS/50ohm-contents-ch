Nel capitolo [sec:unerwuenschte_aussendungen_1] abbiamo già conosciuto le emissioni indesiderate. Tali emissioni devono essere assolutamente evitate, il che può essere ottenuto attraverso diverse misure tecniche – in questa lezione le esamineremo più da vicino. Le emissioni indesiderate nei trasmettitori radio si verificano spesso a causa delle *armoniche*, cioè multipli interi della frequenza fondamentale, nonché delle cosiddette *emissioni spurie*, come mostrato nella figura [ref:e_unerwuenschte_aussendungen_uebersicht]. Iniziamo occupandoci delle armoniche, poiché possono interferire o disturbare altri servizi di radiocomunicazione. Si parla di *disturbo* quando emissioni indesiderate compromettono la ricezione di un altro sistema radio, ad esempio attraverso una qualità di trasmissione peggiore o la perdita di informazioni. Un tipico esempio è l'emissione di un'armonica superiore di un trasmettitore-ricevitore nella banda radio FM, come illustrato nella figura [ref:e_unerwuenschte_aussendungen_oberwelle]. Qui, la frequenza quintupla ($\qty{21,2}{\mega\hertz}\cdot 5 = \qty{106}{\mega\hertz}$) della frequenza fondamentale causa un disturbo. Le emissioni spurie le esamineremo alla fine di questa lezione.

<law>
[VNF Art. 2](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_2)
</law>

<margin>
[picture:1008:e_unerwuenschte_aussendungen_uebersicht:Emissioni indesiderate dovute ad armoniche (OW) ed emissioni spurie (NA)]
</margin>

<margin>
[picture:745:e_unerwuenschte_aussendungen_oberwelle:Disturbo della ricezione radio FM causato dall'armonica superiore di un'emissione radioamatoriale]
</margin>

---

La misurazione delle emissioni indesiderate di un trasmettitore avviene – a differenza della misurazione PEP – sempre all'uscita del trasmettitore includendo l'eventuale rosmetro, eventuali adattatori aggiuntivi e i filtri passa-basso eventualmente utilizzati (cfr. figura [ref:e_unerwuenschte_aussendungen_trx]).
In questo modo si garantisce che vengano misurate solo le emissioni indesiderate che possono raggiungere l'antenna. Per questo scopo, lo strumento di misura più adatto è un analizzatore di spettro. Come esattamente venga eseguito un tale controllo, come appaia lo spettro di frequenza delle armoniche e quali prescrizioni legali e normative si applichino, lo esamineremo più dettagliatamente solo nella sezione [sec:unerwuenschte_aussendungen_3].

<margin>
[picture:917:e_unerwuenschte_aussendungen_trx:Misurazione delle emissioni indesiderate]
</margin>

[question:EJ209]

Un segnale di trasmissione ideale, che emette solo su una frequenza desiderata, dovrebbe essere un'onda sinusoidale ideale. Questa non contiene ulteriori componenti di frequenza oltre alla frequenza fondamentale.

[question:EJ201]

<indepth>
Le forme d'onda che non sono sinusoidali e che contengono in particolare «spigoli e angoli» netti, sono composte da molte diverse componenti di frequenza sinusoidale e contengono molte componenti armoniche. Soprattutto quando i trasmettitori sono sovramodulati, i segnali precedentemente sinusoidali vengono spesso distorti o la loro ampiezza viene troncata. Ciò genera anche massicce componenti armoniche. Ogni deviazione dalla forma sinusoidale ideale deve quindi essere evitata nei segnali di trasmissione ideali. Questo argomento lo esamineremo più in dettaglio nella sezione [sec:unerwuenschte_aussendungen_3]. Con questa applet è comunque possibile già sperimentare la situazione.

[include:fourier]

</indepth>

---

Per la soppressione delle armoniche, nella gamma delle onde corte vengono solitamente utilizzati *filtri per armoniche*. La loro caratteristica è progettata in modo che le frequenze al di sotto di una certa frequenza di taglio attraversino il filtro quasi senza attenuazione, mentre le frequenze al di sopra di questo limite non vengono trasmesse o vengono trasmesse solo fortemente attenuate. Un *filtro per armoniche* è quindi un *filtro passa-basso*, come lo abbiamo già conosciuto nella sezione [sec:schwingkreis_1]. La risposta in frequenza di un tale filtro passa-basso è mostrata nella figura [ref:e_ua_tiefpass]. La figura [ref:e_ua_tiefpass_selbstbau] mostra un filtro passa-basso autocostruito composto da condensatori e bobine avvolte su nuclei toroidali. Quando si cambia banda su un trasmettitore multibanda, di solito viene selezionato anche un filtro per armoniche appropriato. Spesso si sente allora il clic di un relè che effettua questo commutamento.

Che questo argomento sia molto importante è dimostrato dal gran numero di domande d'esame su di esso. Tuttavia, con la conoscenza delle armoniche e dei filtri passa-basso, queste possono essere risposte molto facilmente.

<margin>
[picture:591:e_ua_tiefpass:Risposta in frequenza di un filtro passa-basso]
</margin>

<margin>
[photo:320:e_ua_tiefpass_selbstbau:Filtro passa-basso autocostruito]
</margin>

---

[question:EJ202]
[question:EJ204]
[question:EJ205]
[question:EJ206]
[question:EJ207]
[question:EJ208]
[question:EJ203]

<indepth>
[picture:593:bandpass:Risposta in frequenza di un filtro passa-banda]
  
Un'altra possibilità per sopprimere le armoniche è l'uso di un filtro passa-banda. I filtri passa-banda vengono spesso utilizzati nei trasmettitori a banda singola e nei trasmettitori per la gamma VHF/UHF/SHF. In questo caso, spesso devono essere soppresse anche le componenti del segnale che si generano durante la preparazione del segnale di trasmissione e che possono trovarsi anche al di sotto della frequenza di trasmissione.
</indepth>

Come già accennato in precedenza, i segnali sinusoidali sono essenziali per evitare componenti armoniche. Ciò si ottiene, tra l'altro, facendo sì che gli stadi del trasmettitore, in particolare gli stadi finali di potenza di un trasmettitore, operino senza distorsione. Se viene effettuata una nuova regolazione del punto di lavoro di uno stadio finale di un trasmettitore, è assolutamente necessario verificare successivamente la sua linearità e la povertà di armoniche dell'emissione.

[question:EF404]

Le emissioni indesiderate possono verificarsi anche in prossimità immediata del segnale di trasmissione effettivo (cfr. figura [ref:e_unerwuenschte_aussendungen_uebersicht]) e riguardano quindi spesso altri radioamatori sulla stessa banda. Tali disturbi possono essere soppressi solo con difficoltà o per nulla con i filtri e dovrebbero quindi essere evitati già all'inizio della preparazione del segnale attraverso misure appropriate. Spesso queste *emissioni spurie* – chiamate anche prodotti secondari e colloquialmente indicate come «splatter» – sono causate da un'impostazione troppo alta dell'amplificatore del microfono nel trasmettitore, che provoca un allargamento indesiderato del segnale di trasmissione.

[question:EJ213]
[question:EJ214]

Lo stesso vale anche per le tecniche di trasmissione digitale, come ad esempio il Packet Radio. Per evitare emissioni spurie e superamenti della larghezza di banda consentita, in particolare nei trasmettitori FM modulati in AFSK, è possibile limitare la deviazione o ridurre l'escursione BF.

[question:EJ212]

Anche la stabilità dell'oscillatore utilizzato nel trasmettitore può portare a emissioni al di fuori dei limiti di banda o a disturbare stazioni vicine. Ciò è possibile soprattutto con vecchi apparecchi autocostruiti senza oscillatori stabilizzati al quarzo. I moderni trasmettitori-ricevitori per onde corte, ma anche gli attuali apparecchi autocostruiti e kit, dispongono generalmente di oscillatori di riferimento molto stabili.

[question:EJ216]
