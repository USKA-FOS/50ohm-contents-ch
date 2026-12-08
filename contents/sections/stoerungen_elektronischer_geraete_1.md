Durante l'operazione di trasmettitori – in particolare di trasmettitori ad alta potenza – possono verificarsi vari disturbi ai dispositivi e agli impianti elettronici. Abbiamo già conosciuto tali *disturbi interferenti* e alcune indicazioni di base nel capitolo [sec:stoerungen_vermeiden]. L'obiettivo è evitare il più possibile questi disturbi o eliminarne le cause attraverso adeguate contromisure. In questa lezione vogliamo esaminare più da vicino cause e contromisure. In linea di principio, i dispositivi elettronici possono essere influenzati in due modi:

- Si ha *irradiazione* quando l'alta frequenza raggiunge direttamente l'elettronica di un dispositivo attraverso l'antenna ricevente (figura [ref:e_antenne_einstrahlung]) o a causa di un alloggiamento schermato in modo insufficiente (figura [ref:e_direkteinstrahlung]) e lì provoca disturbi.
- Si hanno *correnti entranti* quando l'alta frequenza entra in un dispositivo attraverso conduttori o cavi, ad esempio attraverso il cavo di alimentazione, il cavo dell'antenna, i cavi degli altoparlanti, ecc. (figura [ref:e_einstroemung])

<margin>
[picture:744:e_antenne_einstrahlung:Irradiazione attraverso l'antenna ricevente]
[picture:746:e_direkteinstrahlung:Irradiazione diretta in un dispositivo]
[picture:747:e_einstroemung:Afflusso attraverso i cavi di collegamento]
</margin>

<indepth>
Si distingue:
  
- *Disturbi condotti* – vengono trasmessi attraverso conduttori elettrici (ad es. cavi di rete, di segnale o dati).
  
- *Disturbi irradiati (o a campo)* – si propagano come onde elettromagnetiche attraverso lo spazio libero.
  
</indepth>

[question:EJ102]
[question:EJ101]

Anche durante il funzionamento conforme alla legge di un trasmettitore, nei ricevitori nelle immediate vicinanze possono verificarsi disturbi durante la ricezione di altre frequenze. A causa delle elevate potenze di trasmissione delle stazioni radioamatoriali e dell'uso di antenne con alto guadagno, possono verificarsi intensità di campo molto elevate localmente e nell'area di radiazione delle antenne. Queste possono sovraeccitare i ricevitori e i loro stadi di ricezione, il che può portare a una riduzione della sensibilità del ricevitore fino al completo blocco della ricezione. Ciò può ad esempio causare il malfunzionamento dei comandi dei cancelli del garage. Spesso anche le luci a LED, controllate da sensori capacitivi, vengono influenzate dalle emissioni. In questo caso si parla di *sovraeccitazione* o *disturbo interferente* dei dispositivi.

[question:EJ106]
[question:EJ107]
[question:EJ103]
[question:EJ112]

Spesso i disturbi interferenti nel vicinato vengono associati al funzionamento di un impianto radioamatoriale. Per dimostrare un eventuale collegamento con le emissioni dell'impianto radioamatoriale, è molto utile la valutazione e, se del caso, la tenuta di un logbook delle emissioni e delle connessioni effettuate. In questo modo si può anche eventualmente escludere che i presunti disturbi nel vicinato siano attribuibili all'impianto radioamatoriale.

[question:EJ122]

Il radioamatore dovrebbe supportare il vicinato in modo cooperativo e orientato alla soluzione e anche presentare proposte per un rimedio. Spesso i problemi possono essere risolti più facilmente con una conversazione diretta che coinvolgendo le autorità. Solo dopo che tutti gli sforzi sono falliti, si può chiedere all'UFCOM di verificare la situazione. Tuttavia, questo dovrebbe essere davvero l'ultimo mezzo per risolvere il problema.

[question:EJ124]

---

<law>
L'individuazione dei disturbi è regolata in 
[OUS Art. 15 cpv. 1](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_15).
</law>

---

[question:VN004]

A questi sforzi appartengono varie misure, come ad esempio:

%- Riduzione della potenza di trasmissione dell'impianto radioamatoriale % Questa dovrebbe essere l'ultima risorsa!
- Schermatura di dispositivi o cavi sensibili
- Installazione di filtri e induttanze di modo comune sul lato ricevente del vicino
- Realizzazione di una messa a terra HF efficace
- Utilizzo di antenne esterne per la ricezione

Queste misure le vogliamo esaminare più da vicino di seguito.

Per evitare disturbi interferenti ai dispositivi, un radioamatore dovrebbe sempre utilizzare solo la *potenza di trasmissione necessaria per una comunicazione soddisfacente* per le sue emissioni.

[question:EJ104]
%[question:EJ105]

Se in un impianto di ricezione sono presenti contemporaneamente più segnali di ricezione forti (ad esempio a causa della ricezione di un trasmettitore locale di un altro servizio di radiocomunicazione e di una forte stazione radioamatoriale nelle vicinanze), nel ricevitore possono generarsi armoniche indesiderate e i loro prodotti di miscelazione a causa della sovraeccitazione degli stadi di ricezione del ricevitore. Questo si chiama *intermodulazione*. L'intermodulazione genera *segnali fantasma* che si verificano solo in presenza dei segnali coinvolti.

[question:EJ120]

Anche in un impianto stereo spento, forti segnali HF possono, attraverso la rettifica nello stadio finale BF in componenti non lineari come transistor, portare a rumori udibili negli altoparlanti. Anche i contatti corrosi tra metalli (ossidi metallici) hanno la proprietà di poter formare effetti di rettifica a causa di non linearità. In questo modo, durante le emissioni della stazione radioamatoriale, possono generarsi prodotti di miscelazione indesiderati sul lato trasmissione o ricezione, che possono portare a un disturbo interferente della ricezione televisiva e radiofonica.

[question:EJ113]
[question:EJ121]


Non tutti i disturbi interferenti possono essere risolti con misure sul lato trasmissione. Spesso anche il dispositivo influenzato stesso non è adatto per il luogo di utilizzo specifico, non soddisfa i requisiti legali vigenti o i cavi di alimentazione e le schermature non sono dimensionati sufficientemente contro le irradiazioni o le correnti entranti ad alta frequenza. In tali casi, è opportuno suggerire ai soggetti interessati delle misure in modo che i problemi possano essere risolti.

Una possibile misura consiste nel schermare i moduli HF il più possibile con un alloggiamento metallico chiuso.

[question:EJ108]

Se un'antenna trasmittente in onde corte si trova nelle vicinanze e parallela a una linea di corrente alternata da $\qty{230}{\volt}$, correnti ad alta frequenza possono essere accoppiate nella rete elettrica. Per mantenere i disturbi nella propria casa il più bassi possibile, si consiglia di utilizzare per le antenne trasmittenti una linea di terra HF separata.

[question:EJ109]
[question:EJ111]

Un'altra possibilità è l'*installazione di filtri nei cavi di alimentazione dei dispositivi* nonché *induttanze di modo comune (induttanze di blocco)* dei cavi di alimentazione.

In particolare, i filtri possono essere installati sul lato del dispositivo influenzato (TV, ricevitore DVB-T2, ricevitore DAB, ecc.) nel percorso di ricezione. Ad esempio, l'intensità di campo di un trasmettitore radioamatoriale in onde corte (ad esempio nell'intervallo di $\qtyrange{3}{30}{\mega\hertz}$) può influenzare la ricezione TV (ad esempio $\qtyrange{470}{690}{\mega\hertz}$). Installando un filtro passa-alto, l'influenza del segnale del trasmettitore radioamatoriale può essere notevolmente ridotta: le componenti di frequenza al di fuori dell'intervallo di ricezione TV – in questo esempio quindi le onde corte – vengono soppresse, in modo che gli stadi di ricezione del dispositivo non possano più essere sovraeccitati.

[question:EJ116]
[question:EJ117]

Spesso il segnale di trasmissione di una stazione radioamatoriale nelle immediate vicinanze di altri dispositivi viene accoppiato nei ricevitori o dispositivi disturbati attraverso la calza dei cavi coassiali o dei cavi di alimentazione. Se ciò provoca disturbi, sui cavi di alimentazione del dispositivo influenzato dovrebbe essere installata una cosiddetta *induttanza di modo comune*. Un'induttanza di modo comune blocca le *correnti di modo comune* sulla calza e sul conduttore interno del dispositivo influenzato. Come induttanze di modo comune vengono tipicamente utilizzati nuclei toroidali o nuclei a clip in ferrite. Un'altra possibilità per evitare disturbi nei cavi di controllo di impianti e dispositivi elettrici è l'uso di cavi di controllo schermati (ad esempio negli impianti citofonici, linee telefoniche, ecc.)

[question:EJ118]
[question:EJ119]
[question:EJ115]
[question:EJ114]

%Anche cattive condizioni di ricezione sul lato del dispositivo influenzato (ad es. antenna da interno TV per la ricezione) possono portare più facilmente a disturbi nella %ricezione. Una possibile contromisura sarebbe l'uso di un'antenna esterna eventualmente con pre-filtri appropriati.

%[question:EJ123]
