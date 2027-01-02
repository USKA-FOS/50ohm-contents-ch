%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, alte Fragen gelöscht, neue Fragen eingefügt 

<left>
[picture:648:n_relaisfunkstellen_aufbau:Schematische Darstellung di un relè con utenti]
</left>
<right>
* Permette una portata maggiore rispetto a una connessione diretta
* Solitamente in posizioni esposte, ad esempio cime di montagne, grattacieli, campanili
* Oppure in satelliti
</right>

<note>
* Non è possibile trasmettere attraverso la montagna
* Con il relè, entrambi i radioamatori possono stabilire una connessione
* Maggiori informazioni sui satelliti più avanti
</note>

---

% ARK: Definizione dal regolamento tedesco, non valida per la Svizzera (come commentato sul sito web)
%una stazione radioamatoriale telecomandata (anche in satelliti) che trasmette emissioni radioamatoriali ricevute, parti di esse o altri segnali immessi o memorizzati, attivati a distanza, e serve ad aumentare la raggiungibilità delle stazioni radioamatoriali

## Relè

* Chiamati anche *repeater* o stazione relè
* Trasmettono regolarmente il loro nominativo, ad esempio HB9UF
* Posizioni esposte aumentano considerevolmente la portata

---

## Chi può gestire un relè?

* I relè sono *stazioni non presidiate*
* In Svizzera solo da *associazioni radioamatoriali*
* Comunicazione all'UFCOM prima della messa in servizio
* Raccomandato: coordinamento delle frequenze tramite USKA

<note>
* Base giuridica: Art. 44 cpv. 2 VNF e foglio informativo radioamatoriale dell'UFCOM, capitolo 1.3
* Comunicazione tramite il portale eGov
* Contatto per il coordinamento delle frequenze: qrg@uska.ch
</note>

---
[question:VN007]
---

## Funzionamento

* Riceve sulla frequenza di ingresso il segnale di una stazione radioamatoriale
* Lo irradia contemporaneamente sulla frequenza di uscita
* Affinché il trasmettitore non disturbi, le frequenze sono diverse
* La differenza si chiama *offset di frequenza* o semplicemente *offset*

---

## Offset usuali in Svizzera

| r: Banda | r: Offset |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{6}{\meter}$ e $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ o $\qty{35}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Offset di frequenza]

---
Esempio relè $\qty{70}{\centi\meter}$ HB9UF sul Pilatus:
* Frequenza di ingresso: $\qty{431,200}{\mega\hertz}$
* Offset: $\qty{-7,600}{\mega\hertz}$
* Frequenza di uscita: $\qty{438,800}{\mega\hertz}$

---
[question:BE401]
---
[question:BE402]
---
[question:BE403]

---

## Funzionamento crossband
* Trasmette e riceve simultaneamente su due bande diverse, ad esempio $\qty{2}{\meter}$ e $\qty{70}{\centi\meter}$
* Possibile anche la conversione del tipo di emissione, ad esempio SSB su FM

---

## Digipeater
* Trasferisce dati anziché voce
* Riceve e invia pacchetti di dati
* L'emissione può avvenire solo in parte o in modo ritardato
* I pacchetti di dati possono essere ripetuti
* Singoli campi di dati possono essere modificati

<note>
* Per Packet Radio, popolare negli anni '90 prima di Internet
* Sarà trattato più in dettaglio più avanti
</note>

---
[question:NF118]
---

## Impostazioni speciali
* Potrebbero essere necessarie ulteriori impostazioni per la connessione al relè
* Tutte le informazioni sono nella *lista dei relè dell'USKA*
* Oltre ai relè FM, ce ne sono per la voce digitale come DMR o D-Star

<note>
Lista dei relè: https://uska.ch/de/funkamateure/repeater-liste-und-bandplaene/hb-voice-repeater-list/
</note>

---
[question:NE309]
---
[question:NE308]
---

## Tono di chiamata e squelch tonale

* La maggior parte dei relè FM si apre solo con il tono corretto
* *Sottotono (CTCSS)*: tono basso per tutta la durata dell'emissione, ad esempio $\qty{71,9}{\hertz}$ per HB9UF
* *Tono di chiamata*: tono breve di $\qty{1750}{\hertz}$ all'inizio, oggi raro
* *Squelch tonale (TSQ)*: Il proprio altoparlante si apre solo con il sottotono corretto

<note>
* Il tono impedisce che disturbi attivino il relè
* Se manca il sottotono o è errato, il relè rimane muto
* Lo squelch tonale funziona solo se il relè trasmette anche il sottotono
</note>

---

## Spaziatura dei canali

* Wide-FM (FM-W): per spaziatura dei canali di $\qty{25}{\kilo\hertz}$
* Narrow-FM (FM-N): per spaziatura dei canali di $\qty{12,5}{\kilo\hertz}$
* In Svizzera sono diffusi entrambi
* Relè con $\qty{12,5}{\kilo\hertz}$: Wide-FM è troppo ampia, distorce e disturba le frequenze vicine
* Relè con $\qty{25}{\kilo\hertz}$: Narrow-FM ha deviazione insufficiente ed è troppo silenziosa

---
[question:BE407]
---
[question:BE417]
---

## Attività radio tramite relè
* Trasmissioni brevi
* nessuna chiamata CQ, solo il proprio nominativo
* quando si preme il tasto per testare, sempre dire il proprio nominativo
* Le stazioni mobili e portatili sono spesso in portata di ricezione solo per breve tempo
* Pausa tra le trasmissioni per permettere ad altre stazioni di inserirsi

---
[question:BE406]
---
[question:BE404]
---

## Sovrapposizione
* Con ingressi vocali simultanei, l'emissione viene disturbata fino a diventare illeggibile
* Evitare la «sovrapposizione» con un passaggio di parola ordinato
* Iniziare a trasmettere solo quando la stazione precedente ha terminato

---
[question:NE310]
---
[question:BE405]

% ARK: Potenza di trasmissione secondo l'AFuV tedesca rimossa, non si applica alla Svizzera

---

## Rapporto

* L'intensità del segnale ricevuto (S) è quella del relè
* Solo la leggibilità (R) viene valutata nel rapporto
* Esempio: «Il tuo rapporto: R = 5», così anche nel log e sulla cartolina QSL

<note>
Oralmente si può aggiungere: «... e il relè lo ricevo con S = 9.»
</note>

---
[question:BE408]
