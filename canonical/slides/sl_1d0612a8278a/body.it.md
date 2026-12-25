%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, alte Fragen gelöscht, neue Fragen eingefügt 

<left>
[picture:648:n_relaisfunkstellen_aufbau:Rappresentazione schematica di un relè con utenti]
</left>
<right>
* Consente una portata maggiore rispetto a una connessione diretta
* Di solito situati in posizioni esposte, ad esempio vette di montagne, grattacieli, campanili
* O in satelliti
</right>

<note>
* Non è possibile trasmettere attraverso la montagna
* Con il relè, entrambi i radioamatori possono stabilire una connessione
* Maggiori informazioni sui satelliti più avanti
</note>

---

## Definizione di relè
una stazione radioamatoriale telecomandata (anche in satelliti) che trasmette telecomandata emissioni radioamatoriali ricevute, loro parti o altri segnali immessi o memorizzati, servendo ad aumentare la raggiungibilità delle stazioni radioamatoriali

---
<left>
* Chiamati anche brevemente: relè o ripetitori
* Trasmettono regolarmente il loro nominativo
</left>
<fragment>
<right>
* I relè non sono gestiti con nominativi personali.
* I relè di solito non sono occupati costantemente.
* I relè non devono necessariamente essere gestiti in posizioni geograficamente esposte.
* Le posizioni geograficamente esposte aumentano notevolmente la portata
</right>
</fragment>

---
[question:VN007]
---

## Funzionamento
<left>
* Riceve sulla frequenza di ingresso il segnale di una stazione radioamatoriale
* Lo irradia contemporaneamente sulla frequenza di uscita
* Affinché il trasmettitore non disturbi, le frequenze sono diverse
</left>
<right>
<fragment>
La distanza è chiamata *scarto di frequenza* o semplicemente *scarto*

| r: Banda | r: Scarto |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Scarto di frequenza]
</fragment>
</right>

---
Esempio di un relè da $\qty{70}{\centi\meter}$:
* Frequenza di ingresso: $\qty{431,275}{\mega\hertz}$
* Scarto: $\qty{-7,600}{\mega\hertz}$
* Frequenza di uscita: $\qty{438,875}{\mega\hertz}$

---
[question:BE401]
---
[question:BE402]
---
[question:BE403]

---

## Funzionamento crossband
* Trasmette e riceve simultaneamente su due bande diverse, ad esempio $\qty{10}{\meter}$ e $\qty{70}{\centi\meter}$
* Possibile anche la conversione del tipo di emissione, ad esempio SSB in FM

---

## Digipeater
* Instrada dati invece della voce
* Riceve e trasmette pacchetti di dati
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
* Potrebbero essere necessarie ulteriori impostazioni (ad esempio sottotono con CTCSS) per la connessione al relè
* Queste informazioni sono disponibili nei repertori dei relè, sui siti web o presso il responsabile del relè
* Oltre ai relè FM, esistono quelli per la voce digitale come DMR o D-Star

<note>
Un esempio di impostazioni aggiuntive è un sottotono con CTCSS
</note>

---
[question:NE309]
---
[question:NE308]
---

## Larghezza di banda del canale
* Lo spazio necessario nello spettro delle frequenze
* Wide-FM: $\qty{25}{\kilo\hertz}$
* Narrow-FM: $\qty{12,5}{\kilo\hertz}$
* I relè preferiscono Narrow-FM, altrimenti i segnali vengono distorti e le frequenze adiacenti disturbate

---
[question:BE407]
---

## Funzionamento senza disturbi
* In linea di principio, tutti i radioamatori possono utilizzare i relè con il loro nominativo assegnato
%* Betreiber kann zur Sicherstellung des störungsfreien Betriebs Funkamateure ausschließen
%* Das BAKOM ist hiervon zu unterrichten

---
[question:BE417]
---

## Funzionamento radio tramite relè
* Passaggi brevi
* nessuna chiamata CQ, solo indicare il proprio nominativo
* quando si preme il tasto per testare, indicare sempre il proprio nominativo
* Le stazioni mobili e portatili sono spesso in portata di ricezione solo per breve tempo
* Pausa tra i passaggi per permettere ad altre stazioni di inserirsi

---
[question:BE406]
---
[question:BE404]
---

## Sovrapposizione
* Con un ingresso vocale simultaneo, l'emissione viene disturbata fino a diventare illeggibile
* Evitare la «sovrapposizione» con un passaggio ordinato
* Iniziare l'emissione solo quando la stazione precedente ha terminato

---
[question:NE310]
---
[question:BE405]

%## Potenza di trasmissione
%* Secondo l'allegato 1 dell'AFuV
%* Per stazione automatica al di sopra di $\qty{30}{\mega\hertz}$ con $\qty{50}{\watt}$ ERP

---
[question:BE408]
---

## Rapporto
* L'intensità del segnale ricevuta (S) è quella del relè
* Viene omessa
* Solo la leggibilità (R) viene valutata nel rapporto
* Non è consuetudine confermare i QSO tramite relè con una QSL
