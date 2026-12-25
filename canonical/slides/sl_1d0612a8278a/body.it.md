%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, alte Fragen gelöscht, neue Fragen eingefügt 

<left>
[picture:648:n_relaisfunkstellen_aufbau:Rappresentazione schematica di un relè con utenti]
</left>
<right>
* Consente una portata maggiore rispetto a una connessione diretta
* Di solito in posizioni esposte, ad esempio cime di montagne, grattacieli, torri (di chiese)
* O su satelliti
</right>

<note>
* Non si può trasmettere attraverso la montagna
* Con il relè entrambi i radioamatori possono stabilire una connessione
* Maggiori informazioni sui satelliti più avanti
</note>

---

## Definizione di relè
una stazione radioamatoriale telecomandata (anche su satelliti) che, attivata a distanza, trasmette emissioni radioamatoriali ricevute, parti di esse o altri segnali immessi o memorizzati, servendo ad aumentare la raggiungibilità delle stazioni radioamatoriali

---
<left>
* Anche chiamato brevemente: relè o ripetitore
* Trasmettono regolarmente il loro nominativo
</left>
<fragment>
<right>
* I relè non sono gestiti con nominativi personali.
* I relè di solito non sono occupati costantemente.
* I relè non devono necessariamente essere situati in posizioni geograficamente esposte.
* Posizioni geograficamente esposte aumentano notevolmente la portata
</right>
</fragment>

---
[question:VN007]
---

## Funzionamento
<left>
* Riceve sulla frequenza d’ingresso il segnale di una stazione radioamatoriale
* Lo irradia contemporaneamente sulla frequenza d’uscita
* Affinché il trasmettitore non disturbi, le frequenze sono diverse
</left>
<right>
<fragment>
La differenza si chiama *offset di frequenza* o semplicemente *offset*

| r: Banda | r: Offset |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Offset di frequenza]
</fragment>
</right>

---
Esempio di un relè a $\qty{70}{\centi\meter}$:
* Frequenza d’ingresso: $\qty{431,275}{\mega\hertz}$
* Offset: $\qty{+7,600}{\mega\hertz}$
* Frequenza d’uscita: $\qty{438,875}{\mega\hertz}$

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
* Trasmette dati invece della voce
* Riceve e invia pacchetti di dati
* L’emissione può avvenire solo in parte o in modo ritardato
* I pacchetti di dati possono essere ripetuti
* Singoli campi di dati possono essere modificati

<note>
* Per Packet Radio, popolare negli anni ’90 prima di Internet
* Verrà trattato più in dettaglio più avanti
</note>

---
[question:NF118]
---

## Impostazioni speciali
* Se necessario, per la connessione al relè sono richieste ulteriori impostazioni (ad esempio sottotono con CTCSS)
* Queste informazioni sono disponibili negli elenchi dei relè, sui siti web o dal responsabile del relè
* Oltre ai relè FM esistono quelli per la voce digitale come DMR o D-Star

<note>
Un esempio di impostazioni aggiuntive è un sottotono con CTCSS
</note>

---
[question:NE309]
---
[question:NE308]
---

## Larghezza di banda del canale
* Lo spazio necessario nello spettro di frequenza
* Wide-FM: $\qty{25}{\kilo\hertz}$
* Narrow-FM: $\qty{12,5}{\kilo\hertz}$
* I relè preferiscono Narrow-FM, altrimenti i segnali sono distorti e le frequenze adiacenti disturbate

---
[question:BE407]
---

## Funzionamento senza disturbi
* In linea di principio, tutti i radioamatori possono utilizzare i relè con il proprio nominativo assegnato
%* Betreiber kann zur Sicherstellung des störungsfreien Betriebs Funkamateure ausschließen
%* Das BAKOM ist hiervon zu unterrichten

---
[question:BE417]
---

## Trasmissione via relè
* Brevi passaggi
* niente chiamate CQ, solo il proprio nominativo
* quando si preme il tasto per testare, sempre dire il proprio nominativo
* Le stazioni mobili e portatili sono spesso in portata di ricezione solo per breve tempo
* Pausa tra i passaggi per permettere ad altre stazioni di inserirsi

---
[question:BE406]
---
[question:BE404]
---

## Sovrapposizione
* Con ingresso vocale simultaneo, l’emissione viene disturbata fino a diventare illeggibile
* Evitare la «sovrapposizione» con un passaggio ordinato
* Iniziare l’emissione solo quando la stazione precedente ha terminato

---
[question:NE310]
---
[question:BE405]

%## Potenza di trasmissione
%* Secondo l’allegato 1 dell’AFuV
%* Per stazione automatica al di sopra di $\qty{30}{\mega\hertz}$ con $\qty{50}{\watt}$ ERP

---
[question:BE408]
---

## Rapporto
* L’intensità del segnale ricevuto (S) è quella del relè
* Si rinuncia a indicarla
* Solo la leggibilità (R) viene valutata nel rapporto
* Non è consuetudine confermare i QSO via relè con una QSL
