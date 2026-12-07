%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, alte Fragen gelöscht, neue Fragen eingefügt 

<left>
[picture:648:n_relaisfunkstellen_aufbau:Schema di una stazione relè con utenti]
</left>
<right>
* Consente una portata maggiore rispetto a una connessione diretta
* Di solito in posizioni esposte, ad es. vette di montagna, grattacieli, torri (di chiese)
* O in satelliti
</right>

<note>
* Non si può trasmettere attraverso la montagna
* Con il relè entrambi i radioamatori possono stabilire una connessione
* Maggiori informazioni sui satelliti più avanti
</note>

---

## Definizione di relè
una stazione radioamatoriale telecomandata (anche in satelliti) che, attivata a distanza, trasmette emissioni radioamatoriali ricevute, loro parti o altri segnali immessi o memorizzati, servendo ad aumentare la raggiungibilità delle stazioni radioamatoriali

---
<left>
* Chiamato anche brevemente: relè o ripetitore
* Trasmettono regolarmente il loro nominativo
</left>
<fragment>
<right>
* I relè non sono gestiti con nominativi personali.
* I relè di solito non sono costantemente presidiati.
* I relè non devono necessariamente essere gestiti in posizioni geograficamente esposte.
* Posizioni geograficamente esposte aumentano considerevolmente la portata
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
La distanza si chiama *scostamento di frequenza* o brevemente *scostamento*

| r: Banda | r: Scostamento |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Scostamento di frequenza]
</fragment>
</right>

---
Esempio di un relè da $\qty{70}{\centi\meter}$:
* Frequenza di ingresso: $\qty{431,275}{\mega\hertz}$
* Scostamento: $\qty{+7,600}{\mega\hertz}$
* Frequenza di uscita: $\qty{438,875}{\mega\hertz}$

---
[question:BE401]
---
[question:BE402]
---
[question:BE403]

---

## Funzionamento crossband
* Trasmette e riceve contemporaneamente su due bande diverse, ad es. $\qty{10}{\meter}$ e $\qty{70}{\centi\meter}$
* Possibile anche la conversione del tipo di emissione, ad es. SSB su FM

---

## Digipeater
* Instrada dati invece di voce
* Riceve e trasmette pacchetti di dati
* L'emissione può avvenire solo in parte o in ritardo
* I pacchetti di dati possono essere ripetuti
* Singoli campi di dati possono essere modificati

<note>
* Per Packet Radio, popolare negli anni '90 prima di Internet
* Ne parleremo più in dettaglio più avanti
</note>

---
[question:NF118]
---

## Impostazioni speciali
* Se necessario, per la connessione al relè sono necessarie ulteriori impostazioni (ad es. sottotono con CTCSS)
* Queste informazioni sono disponibili in elenchi di ripetitori, su siti web o dal responsabile del relè
* Oltre ai ripetitori FM, ce ne sono per la voce digitale come DMR o D-Star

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
* I ripetitori preferiscono Narrow-FM, altrimenti i segnali vengono distorti e le frequenze adiacenti disturbate

---
[question:BE407]
---

## Funzionamento senza interferenze
* In linea di principio, tutti i radioamatori possono utilizzare i relè con il loro nominativo assegnato
%* Il gestore può escludere radioamatori per garantire il funzionamento senza interferenze
%* L'UFCOM deve essere informato di ciò

---
[question:BE417]
---

## Traffico sui ripetitori
* Trasmissioni brevi
* nessuna chiamata CQ, solo il proprio nominativo
* quando si trasmette per testare, sempre dire il proprio nominativo
* Le stazioni mobili e portatili sono spesso in portata di ricezione solo per breve tempo
* Pausa tra le trasmissioni per permettere ad altre stazioni di inserirsi

---
[question:BE406]
---
[question:BE404]
---

## Sovrapposizione
* Con ingresso vocale simultaneo, l'emissione viene disturbata fino all'illegibilità
* Evitare la «sovrapposizione» con un passaggio di parola ordinato
* Iniziare a trasmettere solo quando la stazione precedente ha terminato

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
* Non è consuetudine confermare i QSO via relè con una QSL
