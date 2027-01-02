Durante il funzionamento dei trasmettitori – in particolare di trasmettitori ad alta potenza – possono verificarsi vari disturbi ai dispositivi e agli impianti elettronici. Come comportarsi in caso di tali *disturbi* è stato trattato nella sezione [sec:stoerungen_vermeiden]. Qui esaminiamo le cause tecniche e le contromisure. In linea di principio, i dispositivi elettronici possono essere influenzati in due modi:

- L'*irradiazione* si verifica quando l'alta frequenza raggiunge direttamente l'elettronica di un dispositivo attraverso l'antenna ricevente (figura [ref:e_antenne_einstrahlung]) o a causa di un contenitore schermato in modo insufficiente (figura [ref:e_direkteinstrahlung]), causando disturbi.
- Le *correnti entranti* si verificano quando l'alta frequenza entra in un dispositivo attraverso conduttori o cavi, come ad esempio il cavo di alimentazione, il cavo dell'antenna, i cavi degli altoparlanti, ecc. (figura [ref:e_einstroemung])

Questi percorsi possono presentarsi singolarmente o insieme. Conoscerli facilita la ricerca della causa e la scelta della misura appropriata.

<margin>
[picture:744:e_antenne_einstrahlung:Irradiazione attraverso l'antenna ricevente]
[picture:746:e_direkteinstrahlung:Irradiazione diretta in un dispositivo]
[picture:747:e_einstroemung:Afflusso attraverso i cavi di collegamento]
</margin>

<indepth>
Si distingue tra:
  
- *Disturbi condotti* – vengono trasmessi attraverso conduttori elettrici (ad es. cavi di alimentazione, di segnale o dati).
  
- *Disturbi irradiati (o a campo)* – si propagano come onde elettromagnetiche attraverso lo spazio libero.
  
</indepth>

[question:EJ102]
[question:EJ101]

Anche durante il funzionamento conforme alla legge di un trasmettitore, i ricevitori nelle immediate vicinanze possono subire disturbi durante la ricezione di altre frequenze. A causa delle elevate potenze di trasmissione delle stazioni radioamatoriali e dell'uso di antenne ad alto guadagno, possono verificarsi intensità di campo molto elevate localmente e nell'area di irradiazione delle antenne. Queste possono sovramodulare i ricevitori e i loro stadi di ricezione, il che può portare a una riduzione della sensibilità del ricevitore fino al blocco completo della ricezione. Ciò può, ad esempio, far sì che i comandi dei cancelli automatici non funzionino più come al solito. In un box Internet, la ricezione televisiva può essere interrotta. Spesso anche le luci a LED, controllate da sensori capacitivi, vengono influenzate dalle emissioni. In questo caso si parla di *sovraeccitazione* o *disturbo* dei dispositivi.

[question:EJ106]
[question:EJ107]
[question:EJ103]
[question:EJ112]

---

Contro i disturbi aiutano varie misure, come ad esempio:

%- Riduzione della potenza di trasmissione dell'impianto radioamatoriale % Questa dovrebbe essere l'ultima risorsa!
- Schermatura di dispositivi o cavi sensibili
- Installazione di filtri e induttanze di modo comune sul lato ricevente del vicino
- Realizzazione di una messa a terra HF efficace
- Utilizzo di antenne esterne per la ricezione

Esamineremo queste misure più in dettaglio di seguito.

Se in un impianto di ricezione sono presenti contemporaneamente più segnali di ricezione forti (ad esempio a causa della ricezione di un trasmettitore locale di un altro servizio di radiocomunicazione e di una forte stazione radioamatoriale nelle vicinanze), nel ricevitore possono generarsi armoniche indesiderate e i loro prodotti di miscelazione a causa della sovramodulazione degli stadi di ricezione del ricevitore. Questo fenomeno è chiamato *intermodulazione*. L'intermodulazione genera *segnali fantasma* che si presentano solo in presenza dei segnali coinvolti.

[question:EJ120]

Anche in un impianto stereo spento, forti segnali HF possono, attraverso la rettifica nello stadio finale BF in componenti non lineari come i transistor, portare a rumori udibili negli altoparlanti. Anche i contatti corrosi tra metalli (ossidi metallici) hanno la proprietà di poter formare effetti di rettifica a causa di non linearità. Ciò può causare, durante le emissioni della stazione radioamatoriale, prodotti di miscelazione indesiderati sul lato di trasmissione o di ricezione, che possono portare a un disturbo della ricezione televisiva e radiofonica.

[question:EJ113]
[question:EJ121]


Non tutti i disturbi possono essere risolti con misure sul lato trasmittente. Spesso il dispositivo disturbato stesso non è adatto per la specifica ubicazione, non soddisfa i requisiti legali vigenti o i cavi di alimentazione e le schermature non sono dimensionati sufficientemente contro le irradiazioni o le correnti entranti ad alta frequenza. In tali casi, è consigliabile proporre misure alle persone interessate, in modo che i problemi possano essere risolti.

Una possibile misura consiste nel schermare i moduli HF il più possibile con un contenitore metallico chiuso.

[question:EJ108]

Se un'antenna trasmittente in onde corte si trova vicino e parallela a una linea di corrente alternata da $\qty{230}{\volt}$, correnti ad alta frequenza possono essere accoppiate nella rete elettrica. Per mantenere i disturbi nella propria casa il più bassi possibile, si consiglia di utilizzare un conduttore di terra HF separato per le antenne trasmittenti. La differenza rispetto alla messa a terra di protezione è spiegata nella sezione [sec:schutzerdung_2].

[question:EJ109]
[question:EJ111]

Un'altra possibilità è l'*installazione di filtri nei cavi di alimentazione dei dispositivi* e di *induttanze di modo comune (induttori di blocco)* sui cavi di alimentazione.

In particolare, i filtri possono essere installati sul lato del dispositivo disturbato (ad es. radio FM o DAB+) nel percorso di ricezione. Ad esempio, un trasmettitore in onde corte (ad es. $\qty{28}{\mega\hertz}$) può disturbare la ricezione DAB+ ($\qtyrange{174}{230}{\mega\hertz}$). Installando un filtro passa-alto, l'influenza del segnale del trasmettitore radioamatoriale può essere significativamente ridotta: le componenti di frequenza al di sotto della banda di ricezione – in questo esempio quindi l'onda corta – vengono soppresse, in modo che gli stadi di ricezione del dispositivo non siano più sovramodulati.

[question:EJ116]
[question:EJ117]

Spesso il segnale di trasmissione di una stazione radioamatoriale nelle vicinanze viene accoppiato nei ricevitori o dispositivi disturbati attraverso la calza dei cavi coassiali o dei cavi di alimentazione. Se ciò causa disturbi, dovrebbe essere installata una cosiddetta *induttanza di modo comune* sui cavi di alimentazione del dispositivo disturbato. Un'induttanza di modo comune blocca le *correnti di modo comune* sulla calza e sul conduttore interno del dispositivo disturbato. Come induttanze di modo comune vengono tipicamente utilizzati nuclei toroidali o nuclei a clip in ferrite. Un'altra possibilità per evitare disturbi nei cavi di controllo di impianti e dispositivi elettrici è l'uso di cavi di controllo schermati (ad es. per citofoni, linee telefoniche, ecc.)

[question:EJ118]
[question:EJ119]
[question:EJ115]
[question:EJ114]

%Anche condizioni di ricezione scadenti sul lato del dispositivo disturbato (ad es. antenna da interno TV per la ricezione) possono portare più facilmente a disturbi nella %ricezione. Una possibile contromisura sarebbe l'uso di un'antenna esterna eventualmente con pre-filtri appropriati.

%[question:EJ123]
