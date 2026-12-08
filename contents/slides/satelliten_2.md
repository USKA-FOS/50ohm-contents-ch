## Panoramica
* Non rilevante per l'esame
* Approfondimento della sezione Satelliti
* Orbite, visibilità, effetto Doppler, bilancio di collegamento, antenne, carichi utili, inseguimento

<note>
* Le basi (transponder, uplink/downlink, azimut/elevazione) sono note dalla sezione Satelliti
</note>

---

## Leggi di Keplero
<left>
* *1. Legge delle ellissi:* L'orbita è un'ellisse, la terra si trova in uno dei fuochi
* *2. Legge delle aree:* Più veloce al perigeo, più lento all'apogeo
* *3. Legge dei periodi:* $T^2/a^3$ è costante
</left>
<right>
[picture:10100:a_kepler_ellipse:Ellisse di Keplero con satellite in orbita]
</right>

<note>
* L'orbita circolare è un caso particolare dell'ellisse (entrambi i fuochi coincidono)
* Perigeo: punto più vicino alla terra, Apogeo: punto più lontano dalla terra
* $T$: periodo orbitale, $a$: semiasse maggiore
* Legge delle aree: la velocità relativa rispetto alla stazione radio cambia durante un sorvolo
</note>

---

## Periodo orbitale
* Dipende dal semiasse maggiore dell'orbita
* Orbita circolare: altezza dell'orbita più raggio terrestre
* Orbite basse (LEO): periodo orbitale veloce
* Orbite alte: periodo orbitale lento, area raggiungibile più ampia

<note>
* Diagramma «Periodi orbitali in funzione dell'altezza dell'orbita» nell'approfondimento sul sito web
</note>

---

## Visibilità di un satellite
* Il satellite deve essere sopra l'orizzonte locale
* *AOS* (Acquisition of Signal): inizio del sorvolo
* *LOS* (Loss of Signal): fine del sorvolo
* Azimut ed elevazione cambiano continuamente
* *Footprint:* area di ricezione del satellite

<note>
* Più alto è il satellite, più ampio è il footprint
</note>

---

## Effetto Doppler
* Il satellite si muove rispetto alla stazione radio
* Il satellite si avvicina: la frequenza di ricezione aumenta
* Il satellite si allontana: la frequenza di ricezione diminuisce

$\Delta f \approx f_0 \cdot \dfrac{v_r}{c}$

<fragment>
* La frequenza deve essere inseguita durante il sorvolo
</fragment>

<note>
* $f_0$: frequenza di trasmissione, $v_r$: velocità relativa radiale, $c$: velocità della luce
* È determinante la velocità radiale, non la velocità orbitale totale
* Particolarmente per satelliti LEO, frequenze più elevate e modalità operative a banda stretta
* Le moderne stazioni satellitari compensano automaticamente il Doppler
</note>

---

[include:doppler_visualisierung]

<note>
* Impostare la velocità relativa con il cursore
* La sorgente si avvicina al ricevitore: più fronti d'onda per unità di tempo, frequenza più alta
* Le impostazioni nella vista Speaker non vengono replicate
</note>

---

## Attenuazione nello spazio libero
* Aumenta con la distanza e la frequenza
* Formula di Friis per lo spazio libero:

$L_{FS}=20\log_{10}\left(\dfrac{4\pi d}{\lambda}\right)$

* *Bilancio di collegamento:* considerare insieme tutti i guadagni e le perdite del collegamento

<note>
* $d$: distanza tra trasmettitore e ricevitore, $\lambda$: lunghezza d’onda
* Bilancio di collegamento: potenza di trasmissione, guadagni delle antenne, perdite del cavo, attenuazione nello spazio libero e sensibilità del ricevitore
* dB e dBm sono trattati nella sezione Decibel
</note>

---

## Bilancio di collegamento: lato trasmissione

| l: Grandezza | r: Valore |
| Potenza di trasmissione $\qty{1}{\watt}$ | $\qty{30}{\dBm}$ |
| Cavo e connettori TX | $\qty{-1}{\dB}$ |
| Guadagno antenna di trasmissione | $\qty{+3}{\dBi}$ |
| EIRP | $\qty{+32}{\dBm}$ |
| Attenuazione nello spazio libero ($\qty{2000}{\kilo\meter}$) | $\qty{-141,7}{\dB}$ |

<note>
* Esempio: Downlink di un CubeSat LEO nella banda dei 2 m, frequenza $\qty{145,9}{\mega\hertz}$
* Fortemente semplificato: nella pratica si aggiungono tipo di modulazione, velocità dati, rumore del ricevitore e rumore di fondo
</note>

---

## Bilancio di collegamento: lato ricezione

| l: Grandezza | r: Valore |
| Guadagno antenna di ricezione | $\qty{+8}{\dBi}$ |
| Preamplificatore e cavo RX | $\qty{+13}{\dB}$ |
| Potenza all'ingresso del ricevitore | $\qty{-88,7}{\dBm}$ |
| Sensibilità del ricevitore | $\qty{-104}{\dBm}$ |
| *Margine di collegamento* | $\qty{+15,3}{\dB}$ |

<note>
* $\qty{32}{\dBm} - \qty{141,7}{\dB} + \qty{8}{\dB} + \qty{15}{\dB} - \qty{2}{\dB} = \qty{-88,7}{\dBm}$
* Preamplificatore $\qty{+15}{\dB}$, cavo e connettori RX $\qty{-2}{\dB}$
* Margine di collegamento: riserva tra potenza ricevuta e sensibilità del ricevitore
</note>

---

## Antenne e polarizzazione
* La direzione verso il satellite cambia continuamente
* Antenne con guadagno e direttività adeguati
* Orientare le antenne fortemente direttive seguendo il satellite
* La polarizzazione può ruotare durante il sorvolo
* Polarizzazione lineare o circolare

<note>
* La polarizzazione ruota a causa del movimento e dell'orientamento del satellite
* A seconda dell'applicazione, polarizzazione lineare o circolare
</note>

---

## Carichi utili radio
* *Transponder lineare:* converte un'intera banda di frequenza
  * Più segnali simultaneamente, ad es. SSB e CW
* *Transponder FM:* una singola conversazione FM
* *Digipeater:* riceve dati digitali e li ritrasmette
* *Beacon:* trasmette regolarmente segnali definiti

<note>
* Il digipeater elabora pacchetti di dati, il transponder lineare converte solo lo spettro
* Il beacon mostra: satellite sopra l'orizzonte? Spostamento Doppler? Stato del carico utile?
</note>

---

## Inseguimento satellitare
* Elementi orbitali, ad es. *TLE* (Two-Line Elements)
* Programmi di tracking calcolano da questi:
  * Azimut ed elevazione
  * AOS e LOS
  * Effetto Doppler atteso
* Pianificare sorvoli, inseguire automaticamente apparecchio radio e antenne

<note>
* In Svizzera, [AMSAT-HB](https://amsat-hb.org/) si occupa di attività radioamatoriali via satellite
</note>
