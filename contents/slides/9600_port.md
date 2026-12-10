--- style="font-size: 0.8em;"
## Datenanschluss (9600-Port)

* Zur Umgehung von Filtern bieten manche FM-Funkgeräte einen separaten Port für Digimodes
* Dieser ist oft mit *DATA* oder *9600* beschriftet
* 9600 entspricht der Datenrate in Baud ($\unit{\baud}$), die damit übertragen werden kann
* Daran wird direkt der TNC (Terminal Node Controller) angeschlossen, der mit dem Computer verbunden ist
* Heute oft direkt als USB-Anschluss ausgeführt

---

[photo:303:e_9600_port:Funkgerät mit DATA-Port]

--- style="font-size: 0.7em;"
## Direkter Anschluss

<left>
* Sowohl Senden als auch Empfang finden ohne NF-Filter und NF-Endstufe statt
* Es wird direkt der FM-Modulator oder FM-Demodulator angesprochen
* Signale werden nicht verzerrt
</left>
<right>
[picture:354:e_9600_port_fm_sender:FM-Sender mit Zuführung des $\qty{9600}{\baud}$-Datensignals an Punkt 2]
[picture:355:e_9600_port_fm_empfaenger:FM-Empfänger mit Abgreifen des $\qty{9600}{\baud}$-Datensignals an Punkt 4]
</right>
---
## Anwendungen

<left>
* Wurde früher für Packet Radio verwendet
* Heute für moderne und freie Modi wie M17
</left>
<right>
[photo:185:m17_tnc:Module17, ein TNC für das M17-Übertragungsverfahren]
</right>

---
[question:EF309]
---
[question:EF219]