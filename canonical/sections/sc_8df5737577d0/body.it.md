Nel capitolo [sec:unerwuenschte_aussendungen_1] abbiamo già conosciuto le emissioni indesiderate. Tali emissioni devono essere assolutamente evitate, il che può essere ottenuto attraverso varie misure tecniche – in questa lezione approfondiremo queste misure. Le emissioni indesiderate nei trasmettitori radio spesso si generano a causa delle *armoniche*, cioè multipli interi della frequenza fondamentale, e delle cosiddette *emissioni spurie*, come mostrato nella figura [ref:e_unerwuenschte_aussendungen_uebersicht]. Iniziamo occupandoci delle armoniche, poiché possono interferire o disturbare altri servizi di radiocomunicazione. Si parla di *disturbo* quando emissioni indesiderate compromettono la ricezione di un altro sistema radio, ad esempio attraverso una qualità di trasmissione peggiore o la perdita di informazioni. Un tipico esempio è l'emissione di un'armonica superiore di un trasmettitore-ricevitore nella banda televisiva UHF, come illustrato nella figura [ref:e_unerwuenschte_aussendungen_oberwelle]. Qui, la frequenza quadrupla ($\qty{145,9}{\mega\hertz}\cdot 4 = \qty{583,6}{\mega\hertz}$) della frequenza fondamentale causa un disturbo. Le emissioni spurie le esamineremo alla fine di questa lezione.

<law>
[VNF Art. 2](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_2)
</law>

<margin>
[picture:1008:e_unerwuenschte_aussendungen_uebersicht:Emissioni indesiderate causate da armoniche (OW) ed emissioni spurie (NA)]
</margin>

<margin>
[picture:745:e_unerwuenschte_aussendungen_oberwelle:Disturbo della ricezione DVB-T2 di un televisore causato dall'armonica superiore di un'emissione radioamatoriale]
</margin>

<tip>
In Svizzera dal 2019 non viene più trasmessa televisione terrestre. Tuttavia, nelle regioni di confine è possibile ricevere DVB-T2 dai paesi vicini – ed è proprio questa ricezione che può essere disturbata dalle armoniche.
</tip>

---

La misurazione delle emissioni indesiderate di un trasmettitore – a differenza della misurazione PEP – avviene sempre all'uscita del trasmettitore includendo l'eventuale rosmetro, dispositivi di adattamento aggiuntivi ed eventuali filtri passa-basso utilizzati (cfr. figura [ref:e_unerwuenschte_aussendungen_trx]).
In questo modo si garantisce che vengano misurate solo le emissioni indesiderate che possono raggiungere l'antenna. Come strumento di misura è più adatto un analizzatore di spettro. Come esattamente venga eseguito un tale controllo, come appaia lo spettro di frequenza delle armoniche e quali prescrizioni legali e normative si applichino, lo esamineremo più in dettaglio solo nella sezione [sec:unerwuenschte_aussendungen_3].

<margin>
[picture:917:e_unerwuenschte_aussendungen_trx:Misurazione di emissioni indesiderate]
</margin>

[question:EJ209]

Un segnale di trasmissione ideale, che emette solo su una frequenza desiderata, dovrebbe essere un'onda sinusoidale ideale. Questa non contiene componenti di frequenza oltre alla frequenza fondamentale.

[question:EJ201]

<indepth>
Le forme d'onda che non sono sinusoidali e in particolare contengono «spigoli e angoli» netti, sono composte da molte diverse componenti sinusoidali di frequenza e contengono molte componenti armoniche. Soprattutto quando i trasmettitori sono sovramodulati, segnali precedentemente sinusoidali vengono spesso distorti o la loro ampiezza viene tagliata. Ciò genera anche massicce componenti armoniche. Ogni deviazione dalla forma sinusoidale ideale deve quindi essere evitata nei segnali di trasmissione ideali. Questo argomento lo esamineremo più in dettaglio nella sezione [sec:unerwuenschte_aussendungen_3]. Con questa applet è comunque possibile già sperimentare la situazione.

[include:fourier]

</indepth>

---

Per la soppressione delle armoniche, nella gamma delle onde corte vengono solitamente utilizzati *filtri per armoniche*. La loro caratteristica è progettata in modo che le frequenze al di sotto di una certa frequenza di taglio attraversino il filtro quasi senza attenuazione, mentre le frequenze al di sopra di questo limite non vengono fatte passare o vengono fortemente attenuate. Un *filtro per armoniche* è quindi un *filtro passa-basso*, come già conosciuto nella sezione [sec:schwingkreis_1]. La risposta in frequenza di un tale filtro passa-basso è mostrata nella figura [ref:e_ua_tiefpass]. La figura [ref:e_ua_tiefpass_selbstbau] mostra un filtro passa-basso autocostruito composto da condensatori e bobine avvolte su nuclei toroidali. Quando si cambia banda su un trasmettitore multibanda, di solito viene selezionato anche un filtro per armoniche appropriato. Spesso si sente allora il clic di un relè che effettua questo commutamento.

Che questo argomento sia molto importante è dimostrato dal gran numero di domande d'esame su di esso. Con la conoscenza delle armoniche e dei filtri passa-basso, tuttavia, queste possono essere risposte molto facilmente.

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
  
Un'altra possibilità per sopprimere le armoniche è l'uso di un filtro passa-banda. I filtri passa-banda sono spesso utilizzati nei trasmettitori a banda singola e nei trasmettitori per la gamma VHF/UHF/SHF. In questo caso, spesso devono essere soppresse anche le componenti del segnale che si generano durante la preparazione del segnale di trasmissione e che possono trovarsi anche al di sotto della frequenza di trasmissione.
</indepth>

Come già menzionato in precedenza, i segnali sinusoidali sono essenziali per evitare componenti armoniche. Ciò si ottiene, tra l'altro, facendo in modo che gli stadi del trasmettitore, in particolare gli stadi finali di potenza di un trasmettitore, operino senza distorsione. Se viene effettuata una nuova regolazione del punto di lavoro di uno stadio finale di un trasmettitore, è assolutamente necessario verificare successivamente la sua linearità e la povertà di armoniche dell'emissione.

[question:EF404]

Le emissioni indesiderate possono verificarsi anche in prossimità immediata del segnale di trasmissione effettivo (cfr. figura [ref:e_unerwuenschte_aussendungen_uebersicht]) e riguardano quindi spesso altri radioamatori sulla stessa banda. Tali disturbi possono essere soppressi solo con difficoltà o per niente con i filtri e dovrebbero quindi essere evitati già all'inizio della preparazione del segnale attraverso misure appropriate. Spesso queste *emissioni spurie* – chiamate anche prodotti secondari e colloquialmente denominate «splatter» – si generano a causa di un'impostazione troppo alta dell'amplificatore del microfono nel trasmettitore, che provoca un allargamento indesiderato del segnale di trasmissione.

[question:EJ213]
[question:EJ214]

Lo stesso vale anche per le tecniche di trasmissione digitale, come ad esempio Packet Radio. Per evitare emissioni spurie e superamenti della larghezza di banda consentita, in particolare nei trasmettitori FM modulati in AFSK, è possibile limitare la deviazione o ridurre la modulazione BF.

[question:EJ212]

Anche la stabilità dell'oscillatore utilizzato nel trasmettitore può causare emissioni al di fuori dei limiti di banda o disturbare stazioni vicine. Ciò è possibile soprattutto con vecchi apparecchi autocostruiti senza oscillatori stabilizzati al quarzo. I moderni trasmettitori-ricevitori per onde corte, ma anche gli attuali apparecchi autocostruiti e kit, dispongono generalmente di oscillatori di riferimento molto stabili.

[question:EJ216]
