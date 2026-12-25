--- style="font-size: 0.8em;"
## Porta dati (porta 9600)

* Per bypassare i filtri, alcuni apparecchi radio FM offrono una porta separata per le modalità digitali
* Questa è spesso etichettata con *DATA* o *9600*
* 9600 corrisponde alla velocità dati in baud ($\unit{\baud}$) che può essere trasmessa
* Ad essa viene collegato direttamente il TNC (Terminal Node Controller), che è connesso al computer
* Oggi spesso implementato direttamente come porta USB

---

[photo:303:e_9600_port:Apparecchio radio con porta DATA]

--- style="font-size: 0.7em;"
## Collegamento diretto

<left>
* Sia la trasmissione che la ricezione avvengono senza filtro BF e stadio finale BF
* Viene acceso direttamente il modulatore FM o il demodulatore FM
* I segnali non vengono distorti
</left>
<right>
[picture:354:e_9600_port_fm_sender:Trasmettitore FM con alimentazione del segnale dati $\qty{9600}{\baud}$ al punto 2]
[picture:355:e_9600_port_fm_empfaenger:Ricevitore FM con prelievo del segnale dati $\qty{9600}{\baud}$ al punto 4]
</right>
---
## Applicazioni

<left>
* In passato utilizzato per Packet Radio
* Oggi per modalità moderne e libere come M17
</left>
<right>
[photo:185:m17_tnc:Module17, un TNC per la procedura di trasmissione M17]
</right>

---
[question:EF309]
---
[question:EF219]