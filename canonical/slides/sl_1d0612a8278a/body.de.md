%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, alte Fragen gelöscht, neue Fragen eingefügt 

<left>
[picture:648:n_relaisfunkstellen_aufbau:Schematische Darstellung eines Relais mit Nutzern]
</left>
<right>
* Ermöglicht eine größere Reichweite als bei direkter Verbindung
* Meist an exponierten Standorten, z.B. Berggipfeln, Hochhäusern, (Kirch-)Türmen
* Oder in Satelliten
</right>

<note>
* Durch den Berg lässt sich nicht durchfunken
* Mit dem Relais können beide Funkamateure eine Verbindung aufbauen
* Mehr zu Satelliten später
</note>

---

% ARK: Definition aus der deutschen Verordnung, für die Schweiz nicht gültig (wie auf der Webseite auskommentiert)
%eine fernbediente Amateurfunkstation (auch in Satelliten), die empfangene Amateurfunkaussendungen, Teile davon oder sonstige eingespeiste oder eingespeicherte Signale fernausgelöst aussendet und dabei zur Erhöhung der Erreichbarkeit von Amateurfunkstationen dient

## Relais

* Auch *Repeater* oder Relaisfunkstelle genannt
* Senden regelmäßig ihr Rufzeichen aus, z.B. HB9UF
* Exponierte Standorte erhöhen die Reichweite beträchtlich

---

## Wer darf ein Relais betreiben?

* Relais sind *unbediente Stationen*
* In der Schweiz nur durch *Amateurfunkvereine*
* Meldung an das BAKOM vor der Inbetriebnahme
* Empfohlen: Frequenzkoordination durch die USKA

<note>
* Rechtsgrundlage: Art. 44 Abs. 2 VNF und Merkblatt Amateurfunk des BAKOM, Kapitel 1.3
* Meldung über das eGov-Portal
* Kontakt für die Frequenzkoordination: qrg@uska.ch
</note>

---
[question:VN007]
---

## Funktionsweise

* Empfängt auf der Eingabefrequenz das Signal einer Amateurfunkstation
* Strahlt es zeitgleich auf der Ausgabefrequenz aus
* Damit der Sender nicht stört, sind die Frequenzen unterschiedlich
* Den Abstand nennt man *Frequenzablage* oder kurz *Ablage*

---

## Übliche Ablagen in der Schweiz

| r: Band | r: Ablage |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{6}{\meter}$ und $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ oder $\qty{35}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Frequenzablage]

---
Beispiel $\qty{70}{\centi\meter}$-Relais HB9UF auf dem Pilatus:
* Eingabefrequenz: $\qty{431,200}{\mega\hertz}$
* Ablage: $\qty{-7,600}{\mega\hertz}$
* Ausgabefrequenz: $\qty{438,800}{\mega\hertz}$

---
[question:BE401]
---
[question:BE402]
---
[question:BE403]

---

## Crossband-Betrieb
* Sendet und empfängt gleichzeitig auf zwei verschiedenen Bändern, z.B. $\qty{2}{\meter}$ und $\qty{70}{\centi\meter}$
* Umsetzung der Sendeart auch möglich, z.B. SSB auf FM

---

## Digipeater
* Vermittelt Daten statt Sprache
* Empfängt und sendet Datenpakete
* Aussendung kann nur in Teilen oder zeitversetzt geschehen
* Datenpakete können wiederholt werden
* Einzelne Datenfelder können geändert werden

<note>
* Für Packet Radio, was in den 90ern vor dem Internet beliebt war
* Kommt später etwas ausführlicher
</note>

---
[question:NF118]
---

## Besondere Einstellungen
* Ggf. sind weitere Einstellungen für die Verbindung zum Relais notwendig
* Alle Angaben stehen in der *Relaisliste der USKA*
* Neben FM-Relais gibt es welche für digitale Sprache wie DMR oder D-Star

<note>
Relaisliste: https://uska.ch/de/funkamateure/repeater-liste-und-bandplaene/hb-voice-repeater-list/
</note>

---
[question:NE309]
---
[question:NE308]
---

## Tonruf und Tonsquelch

* Die meisten FM-Relais öffnen nur mit dem richtigen Ton
* *Subton (CTCSS)*: tiefer Ton während der ganzen Aussendung, z.B. $\qty{71,9}{\hertz}$ bei HB9UF
* *Tonruf*: kurzer Ton von $\qty{1750}{\hertz}$ zu Beginn, heute selten
* *Tonsquelch (TSQ)*: Der eigene Lautsprecher öffnet nur beim richtigen Subton

<note>
* Der Ton verhindert, dass Störungen das Relais einschalten
* Fehlt der Subton oder ist er falsch, bleibt das Relais stumm
* Tonsquelch geht nur, wenn das Relais den Subton auch aussendet
</note>

---

## Kanalabstand

* Wide-FM (FM-W): für Kanalabstand $\qty{25}{\kilo\hertz}$
* Narrow-FM (FM-N): für Kanalabstand $\qty{12,5}{\kilo\hertz}$
* In der Schweiz sind beide verbreitet
* Relais mit $\qty{12,5}{\kilo\hertz}$: Wide-FM ist zu breit, verzerrt und stört benachbarte Frequenzen
* Relais mit $\qty{25}{\kilo\hertz}$: Narrow-FM hat zu wenig Hub und ist zu leise

---
[question:BE407]
---
[question:BE417]
---

## Funkbetrieb über Relais
* Kurze Durchgänge
* keine CQ-Rufe, nur das eigene Rufzeichen nennen
* beim Auftasten zum Testen immer das eigene Rufzeichen nennen
* Mobile und portable Stationen sind oft nur kurzzeitig in Empfangsreichweite
* Pause zwischen den Durchgängen zum Reinmelden anderer Stationen

---
[question:BE406]
---
[question:BE404]
---

## Doppeln
* Bei gleichzeitiger Spracheingabe wird die Aussendung bis zur Unlesbarkeit gestört
* "Doppeln" durch ordentliche Übergabe vermeiden
* Aussendung erst dann beginnen, wenn die vorige Station beendet hat

---
[question:NE310]
---
[question:BE405]

% ARK: Sendeleistung nach der deutschen AFuV entfernt, gilt nicht für die Schweiz

---

## Rapport

* Empfangene Signalstärke (S) ist die des Relais
* Nur die Lesbarkeit (R) wird im Rapport beurteilt
* Beispiel: «Dein Rapport: R = 5», so auch im Log und auf der QSL-Karte

<note>
Mündlich kann man ergänzen: «... und das Relais empfange ich mit S = 9.»
</note>

---
[question:BE408]
