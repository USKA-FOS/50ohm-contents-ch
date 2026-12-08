<attention>
La radio via satellite è già trattata nel corso HB3 tra le normative fondamentali e la tecnica operativa. Gli aspetti tecnici avanzati sono approfonditi nel corso HB9 nel capitolo [sec:satelliten_2].
</attention>

<margin>
[photo:124:n_satellit_oscar1:Modello del primo satellite radioamatoriale OSCAR 1, che nel 1961 trasmise per 22 giorni dalla sua orbita terrestre un segnale pilota nella banda dei $\qty{2}{\meter}$, ascoltato da 570 radioamatori di 28 paesi]
</margin>

---

I satelliti orbitano attorno alla Terra su traiettorie circolari o ellittiche e a diverse altezze.
Dal 1961, tra questi ci sono anche i satelliti radioamatoriali. Questi sono chiamati OSCAR. È l'abbreviazione di «Orbiting Satellite Carrying Amateur Radio» («Satellite orbitante che trasporta radioamatori»). Il primo satellite radioamatoriale fu chiamato OSCAR 1 ([ref:n_satellit_oscar1]). OSCAR 1 fu solo l'inizio. Negli anni successivi - fino ad oggi - è stata lanciata nello spazio una serie di carichi utili radioamatoriali sempre più sofisticati. Chi è interessato alla storia dei satelliti radioamatoriali può trovare maggiori informazioni nella [History of AMSAT](https://www.amsat.org/amsat-history/).
% Con l'ultima frase è soddisfatto anche il requisito di citare la fonte.
[question:BE415]

In questo capitolo impareremo «Cos'è un satellite radioamatoriale?» e «Come si muove?». Nel capitolo [sec:satelliten_2] scopriremo poi «Come si effettua effettivamente un collegamento radio via satellite?».

I relè trasportati sono chiamati «transponder». La frequenza di ingresso, cioè il collegamento radio dalla Terra al satellite, è chiamata «uplink» nella radio via satellite. La frequenza di uscita, cioè il collegamento radio dal satellite alla Terra, è invece chiamata «downlink». Per uplink e downlink vengono spesso utilizzate bande di frequenza diverse, perché ciò permette un disaccoppiamento più semplice tra il segnale trasmesso e il segnale ricevuto.

<indepth>
Diverse altezze di volo e orbite dei satelliti consentono una vasta gamma di applicazioni satellitari, dalla comunicazione alla navigazione, fino alla ricerca scientifica e all'osservazione della Terra. Di seguito presentiamo le principali altezze di volo o orbite.
  
*Caratterizzazione delle orbite satellitari (orbits)*

Le orbite satellitari possono essere descritte in base a diverse proprietà. I termini LEO, MEO e GEO si riferiscono principalmente all'altezza dell'orbita. Termini come HEO o Polar Orbit descrivono invece altre proprietà dell'orbita, in particolare la sua forma o inclinazione. Queste classificazioni possono quindi sovrapporsi. Di seguito presentiamo le principali altezze o orbite.

*Orbite basse (Low Earth Orbit - LEO)*
I satelliti in orbita bassa sono tipicamente posizionati ad altezze di circa 160 a 2'000 chilometri sopra la Terra. Si tratta di orbite relativamente vicine alla superficie terrestre. In questa regione si muovono molti satelliti per l'osservazione della Terra, come i satelliti meteorologici o i satelliti per il monitoraggio ambientale. La vicinanza alla Terra consente un'elevata risoluzione nell'acquisizione di dati e immagini. La breve distanza dalla Terra permette collegamenti radio relativamente brevi e quindi una bassa attenuazione nello spazio libero. Allo stesso tempo, i satelliti LEO si muovono rapidamente nel cielo e sono visibili da una determinata stazione radio solo durante un sorvolo temporaneamente limitato.

*Orbite medie (Medium Earth Orbit - MEO)*
Le orbite medie si estendono ad altezze di circa 2'000 a 35'786 chilometri sopra la Terra. Questa regione ospita spesso satelliti di navigazione, come quelli utilizzati per il noto sistema GPS. Poiché i satelliti qui impiegano più tempo per orbitare attorno alla Terra, offrono un equilibrio tra copertura e precisione per la navigazione e il posizionamento. Con l'aumentare dell'altezza dell'orbita, si allunga il periodo orbitale. Allo stesso tempo, aumenta l'area raggiungibile da un satellite.

*Orbita geostazionaria (Geostationary Orbit – GEO)*
Ad altezze di circa 35'786 chilometri sopra la superficie terrestre si trovano le orbite geostazionarie. Un satellite geostazionario si muove su un'orbita quasi circolare sopra l'equatore nella stessa direzione di rotazione e con la stessa velocità angolare della Terra. Di conseguenza, visto dalla Terra, appare quasi fermo nel cielo. Ciò consente a una stazione di terra di puntare la sua antenna permanentemente nella stessa posizione. I satelliti geostazionari sono quindi particolarmente adatti per applicazioni di comunicazione e consentono una copertura costante di una determinata area.
Un'orbita geosincrona ha un periodo orbitale di circa un giorno siderale, cioè 23 ore, 56 minuti e 4 secondi. Una forma particolare di questa è l'orbita geostazionaria (Geostationary Orbit, GEO) a un'altezza di circa 35'786 chilometri sopra l'equatore. [QO-100](https://amsat-dl.org/p4-a-nb-transponder-bandplan-und-betriebsrichtlinien/) è il carico utile radioamatoriale sul satellite geostazionario Es’hail-2 ed è stato il primo carico utile radioamatoriale in un'orbita geostazionaria.

*Orbite altamente ellittiche (Highly Elliptical Orbit - HEO)*
Le orbite altamente ellittiche hanno una forma ellittica fortemente eccentrica. Il satellite è significativamente più lontano dalla Terra durante una parte dell'orbita rispetto al resto del ciclo orbitale. Le orbite HEO possono essere progettate in modo che un satellite rimanga visibile a lungo ad alte latitudini geografiche. Sono quindi adatte, ad esempio, per applicazioni che richiedono una buona copertura delle regioni polari. HEO non è una pura classe di altezza come LEO o MEO, ma descrive principalmente la forma dell'orbita.

*Orbite polari (Polar Orbit)*
I satelliti che operano in orbite polari volano sopra i poli della Terra. In un'orbita polare, l'inclinazione dell'orbita è di circa 90 gradi. Poiché la Terra ruota sotto l'orbita del satellite, nel corso del tempo possono essere sorvolate quasi tutte le regioni della superficie terrestre. Poiché queste orbite forniscono una copertura completa della superficie terrestre nel tempo, sono spesso utilizzate per indagini scientifiche, monitoraggio ambientale e osservazione della Terra.

Anche un'orbita polare non è una classe di altezza separata. Un satellite può, ad esempio, operare contemporaneamente in un'orbita LEO e in un'orbita polare.
</indepth>

[question:BE416]
[question:BE411]
[question:BE412]
[question:NF113]

---

Nell'utilizzo della comunicazione satellitare, l'orientamento delle antenne è di fondamentale importanza. I termini *Azimut* e *Elevazione* giocano un ruolo chiave. Descrivono l'orientamento orizzontale e l'angolo verticale sotto il quale un satellite è percepito dalla superficie terrestre.
* L'*Azimut* è la direzione lungo l'orizzonte in cui si guarda per vedere il satellite. Di solito è misurato in gradi e va da $\qty{0}{\degree}$ (nord) a $\qty{90}{\degree}$ (est), $\qty{180}{\degree}$ (sud) fino a $\qty{270}{\degree}$ (ovest).
* L'*Elevazione* è l'angolo verticale sotto il quale un satellite si trova sopra l'orizzonte. È anch'esso misurato in gradi e varia da $\qty{0}{\degree}$ (direttamente all'orizzonte) a $\qty{90}{\degree}$ (perpendicolarmente sopra di sé).

<margin>
[picture:876:n_azimut_elevation:Azimut ed elevazione nello spazio]
</margin>

<wordorigin>
Il termine *Azimut* deriva dall'arabo *as-sumūt*, («le vie»). *Elevazione* deriva dal latino elevare («sollevare»).
</wordorigin>

[question:BE413]
[question:BE414]

Nel servizio di radioamatore via satellite vale un'eccezione all'obbligo di utilizzare solo linguaggio aperto. Alle stazioni di comando è eccezionalmente permesso cifrare i segnali di comando ai satelliti radioamatoriali allo scopo di occultarli. Ciò significa che, in via eccezionale, possono essere utilizzate procedure di cifratura che impediscono a terzi di leggere il contenuto dei segnali di comando. Questo serve a proteggere i satelliti da comandi di controllo da parte di persone non autorizzate.

[question:VA303]
[question:VN026]


%Nella legge tedesca - ma non a livello internazionale - questa regola si applica anche ai segnali di comando per stazioni automatiche, telecomandate e remote. Domanda corrispondente VD104 eliminata.
