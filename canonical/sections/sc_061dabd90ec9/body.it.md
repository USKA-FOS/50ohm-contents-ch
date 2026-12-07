Durante l'operazione di trasmettitori – specialmente di trasmettitori ad alta potenza – possono verificarsi varie interferenze con dispositivi e impianti elettronici. Questi *disturbi* e alcune indicazioni di base sono già stati presentati nel capitolo [sec:stoerungen_vermeiden]. L'obiettivo è evitare il più possibile questi disturbi o eliminarne le cause attraverso appropriate contromisure. In questa lezione esamineremo più da vicino cause e contromisure. In linea di principio, i dispositivi elettronici possono essere influenzati in due modi:

- *Irraggiamento* si verifica quando l'alta frequenza raggiunge direttamente l'elettronica di un dispositivo tramite l'antenna ricevente (figura [ref:e_antenne_einstrahlung]) o a causa di un involucro insufficientemente schermato (figura [ref:e_direkteinstrahlung]), causando disturbi.
- *Correnti entranti* si verificano quando l'alta frequenza entra in un dispositivo tramite conduttori o cavi, ad esempio tramite il cavo di alimentazione, il cavo dell'antenna, i cavi degli altoparlanti, ecc. (figura [ref:e_einstroemung])

<margin>
[picture:744:e_antenne_einstrahlung:Irraggiamento tramite l'antenna ricevente]
[picture:746:e_direkteinstrahlung:Irraggiamento diretto in un dispositivo]
[picture:747:e_einstroemung:Afflusso tramite cavi di collegamento]
</margin>

<indepth>
Si distingue tra:
  
- *Disturbi condotti* – vengono trasmessi tramite conduttori elettrici (ad es. cavi di rete, di segnale o dati).
  
- *Disturbi irradiati (o a campo)* – si propagano come onde elettromagnetiche attraverso lo spazio libero.
  
</indepth>

[question:EJ102]
[question:EJ101]

Anche durante l'operazione conforme alla legge di un trasmettitore, possono verificarsi disturbi nella ricezione di altre frequenze su ricevitori nelle immediate vicinanze. A causa delle elevate potenze di trasmissione delle stazioni radioamatoriali e dell'uso di antenne ad alto guadagno, possono verificarsi intensità di campo molto elevate localmente e nell'area di irradiazione delle antenne. Queste possono sovraeccitare i ricevitori e i loro stadi di ricezione, portando a una riduzione della sensibilità del ricevitore fino al blocco completo della ricezione. Ciò può ad esempio causare il malfunzionamento dei comandi dei cancelli dei garage. Spesso anche le luci a LED, controllate da sensori capacitivi, vengono influenzate dalle emissioni. In questo caso si parla di *sovraeccitazione* o *disturbo* dei dispositivi.

[question:EJ106]
[question:EJ107]
[question:EJ103]
[question:EJ112]

Spesso i disturbi nelle vicinanze vengono associati all'operazione di una stazione radioamatoriale. Per dimostrare un eventuale collegamento con le emissioni della stazione radioamatoriale, è molto utile la valutazione e, se necessario, la tenuta di un registro delle emissioni e delle connessioni effettuate. In questo modo può anche essere eventualmente escluso che i presunti disturbi nelle vicinanze siano attribuibili alla stazione radioamatoriale.

[question:EJ122]

Il radioamatore dovrebbe supportare i vicini in modo cooperativo e orientato alla soluzione, nonché presentare proposte per un rimedio. Spesso i problemi possono essere risolti più facilmente attraverso un dialogo diretto piuttosto che coinvolgendo le autorità. Solo dopo che tutti gli sforzi sono falliti, si può chiedere all'UFCOM di verificare la situazione. Tuttavia, questo dovrebbe essere veramente l'ultima risorsa per risolvere il problema.

[question:EJ124]

---

<law>
L'individuazione dei disturbi è regolata in 
[VNF Art. 15 Abs 1](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_15).
</law>

---

[question:VN004]

A questi sforzi appartengono varie misure, come ad esempio:

%- Riduzione della potenza di trasmissione dell'impianto radioamatoriale % Questa dovrebbe essere l'ultima risorsa!
- Schermatura di dispositivi o cavi sensibili
- Installazione di filtri e induttanze di modo comune sul lato ricevente del vicino
- Realizzazione di una messa a terra efficace per l'alta frequenza
- Utilizzo di antenne esterne per la ricezione

Esamineremo queste misure più in dettaglio di seguito.

Per evitare disturbi ai dispositivi, un radioamatore dovrebbe sempre utilizzare solo la *potenza di trasmissione necessaria per una comunicazione soddisfacente* per le sue emissioni.

[question:EJ104]
[question:EJ105]

Se in un impianto di ricezione sono presenti contemporaneamente più segnali di ricezione forti (ad esempio a causa della ricezione di un trasmettitore locale di un altro servizio di radiocomunicazione e di una forte stazione radioamatoriale nelle vicinanze), nel ricevitore possono generarsi armoniche indesiderate e i loro prodotti di miscelazione a causa della sovraeccitazione degli stadi di ricezione del ricevitore. Questo si chiama *intermodulazione*. L'intermodulazione genera *segnali fantasma* che si verificano solo in presenza dei segnali coinvolti.

[question:EJ120]

Anche in un impianto stereo spento, forti segnali in alta frequenza possono, attraverso la rettifica nello stadio finale BF su componenti non lineari come transistor, portare a rumori udibili negli altoparlanti. Anche i contatti corrosi tra metalli (ossidi metallici) hanno la proprietà di poter formare effetti di rettifica a causa di non linearità. Ciò può generare prodotti di miscelazione indesiderati sul lato trasmissione o ricezione durante le emissioni della stazione radioamatoriale, che possono portare a disturbi nella ricezione televisiva e radiofonica.

[question:EJ113]
[question:EJ121]


Non tutti i disturbi possono essere risolti con misure sul lato trasmissione. Spesso anche il dispositivo influenzato stesso non è adatto per la rispettiva ubicazione, non soddisfa i requisiti legali vigenti o i cavi di alimentazione e le schermature non sono dimensionati sufficientemente contro irraggiamenti o correnti entranti ad alta frequenza. In tali casi, è opportuno suggerire ai soggetti interessati misure affinché i problemi possano essere risolti.

Una possibile misura consiste nel schermare i moduli in alta frequenza il più possibile con un involucro metallico chiuso.

[question:EJ108]

Se un'antenna trasmittente in onde corte si trova vicino e parallela a un cavo di alimentazione a corrente alternata da $\qty{230}{\volt}$, correnti ad alta frequenza possono essere accoppiate nella rete elettrica. Per mantenere i disturbi nella propria casa il più bassi possibile, si consiglia di utilizzare per le antenne trasmittenti un cavo di terra per l'alta frequenza separato.

[question:EJ109]
[question:EJ111]

Un'altra possibilità è l'*installazione di filtri nei cavi di alimentazione dei dispositivi* nonché *induttanze di modo comune (soppressione)* dei cavi di alimentazione.

In particolare, i filtri possono essere installati sul lato del dispositivo influenzato (TV, ricevitore DVB-T2, ricevitore DAB, ecc.) nel percorso di ricezione. Ad esempio, l'intensità di campo di un trasmettitore radioamatoriale in onde corte (ad esempio nell'intervallo di $\qtyrange{3}{30}{\mega\hertz}$) può influenzare la ricezione TV (ad esempio $\qtyrange{470}{690}{\mega\hertz}$). Installando un filtro passa-alto, l'influenza del segnale del trasmettitore radioamatoriale può essere significativamente ridotta: le componenti di frequenza al di fuori dell'intervallo di ricezione TV – in questo esempio quindi le onde corte – vengono soppresse, in modo che gli stadi di ricezione del dispositivo non possano più essere sovraeccitati.

[question:EJ116]
[question:EJ117]

Spesso il segnale di trasmissione di una stazione radioamatoriale nelle vicinanze di altri dispositivi viene accoppiato nel ricevitore o dispositivo disturbato tramite la calza dei cavi coassiali o dei cavi di alimentazione. Se ciò causa disturbi, sui cavi di alimentazione del dispositivo influenzato dovrebbe essere installata una cosiddetta *induttanza di modo comune*. Un'induttanza di modo comune blocca le *correnti di modo comune* sulla calza e sul conduttore interno del dispositivo influenzato. Come induttanze di modo comune vengono tipicamente utilizzati nuclei toroidali o nuclei a clip in ferrite. Un'altra possibilità per evitare disturbi nei cavi di controllo di impianti e dispositivi elettrici è l'uso di cavi di controllo schermati (ad esempio negli impianti citofonici, linee telefoniche, ecc.)

[question:EJ118]
[question:EJ119]
[question:EJ115]
[question:EJ114]

%Anche condizioni di ricezione scadenti sul lato del dispositivo influenzato (ad esempio antenna TV da interno per la ricezione) possono portare più facilmente a disturbi nella %ricezione. Una possibile contromisura sarebbe l'uso di un'antenna esterna eventualmente con prefiltri appropriati.

%[question:EJ123]
