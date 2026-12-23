## Überblick
* Nicht prüfungsrelevant
* Vertiefung zum Abschnitt Satelliten
* Umlaufbahnen, Sichtbarkeit, Dopplereffekt, Linkbudget, Antennen, Nutzlasten, Tracking

<note>
* Grundlagen (Transponder, Uplink/Downlink, Azimut/Elevation) sind aus dem Abschnitt Satelliten bekannt
</note>

---

## Keplersche Gesetze
<left>
* *1. Ellipsengesetz:* Bahn ist eine Ellipse, die Erde steht in einem Brennpunkt
* *2. Flächengesetz:* Im Perigäum schneller, im Apogäum langsamer
* *3. Umlaufgesetz:* $T^2/a^3$ ist konstant
</left>
<right>
[picture:10100:a_kepler_ellipse:Kepler Ellipse mit Satellit im Umlauf]
</right>

<note>
* Kreisbahn ist ein Sonderfall der Ellipse (beide Brennpunkte fallen zusammen)
* Perigäum: erdnächster Punkt, Apogäum: erdfernster Punkt
* $T$: Umlaufzeit, $a$: grosse Halbachse
* Flächengesetz: Relativgeschwindigkeit zur Funkstation ändert sich während eines Überflugs
</note>

---

## Umlaufzeit
* Hängt von der grossen Halbachse der Bahn ab
* Kreisbahn: Bahnhöhe plus Erdradius
* Niedrige Bahnen (LEO): schneller Umlauf
* Hohe Bahnen: langsamer Umlauf, grösseres erreichbares Gebiet

<note>
* Diagramm "Umlaufzeiten in Funktion der Höhe der Bahn" in der Vertiefung auf der Webseite
</note>

---

## Sichtbarkeit eines Satelliten
* Satellit muss über dem lokalen Horizont stehen
* *AOS* (Acquisition of Signal): Beginn des Überflugs
* *LOS* (Loss of Signal): Ende des Überflugs
* Azimut und Elevation ändern sich laufend
* *Footprint:* Empfangsgebiet des Satelliten

<note>
* Je höher der Satellit, desto grösser der Footprint
</note>

---

## Dopplereffekt
* Satellit bewegt sich relativ zur Funkstation
* Satellit nähert sich: Empfangsfrequenz steigt
* Satellit entfernt sich: Empfangsfrequenz sinkt

$\Delta f \approx f_0 \cdot \dfrac{v_r}{c}$

<fragment>
* Frequenz muss während des Überflugs nachgeführt werden
</fragment>

<note>
* $f_0$: Sendefrequenz, $v_r$: radiale Relativgeschwindigkeit, $c$: Lichtgeschwindigkeit
* Massgebend ist die radiale Geschwindigkeit, nicht die gesamte Bahngeschwindigkeit
* Besonders bei LEO-Satelliten, höheren Frequenzen und schmalbandigen Betriebsarten
* Moderne Satellitenstationen kompensieren den Doppler automatisch
</note>

---

[include:doppler_visualisierung]

<note>
* Mit dem Schieberegler die Relativgeschwindigkeit einstellen
* Quelle bewegt sich auf den Empfänger zu: mehr Wellenfronten pro Zeit, höhere Frequenz
* Einstellungen im Speaker View werden nicht gespiegelt
</note>

---

## Freiraumdämpfung
* Nimmt mit Entfernung und Frequenz zu
* Friis'sche Freiraumformel:

$L_{FS}=20\log_{10}\left(\dfrac{4\pi d}{\lambda}\right)$

* *Linkbudget:* alle Gewinne und Verluste der Strecke zusammen betrachten

<note>
* $d$: Entfernung zwischen Sender und Empfänger, $\lambda$: Wellenlänge
* Linkbudget: Sendeleistung, Antennengewinne, Kabelverluste, Freiraumdämpfung und Empfängerempfindlichkeit
* dB und dBm werden im Abschnitt Dezibel behandelt
</note>

---

## Linkbudget: Sendeseite

| l: Grösse | r: Wert |
| Sendeleistung $\qty{1}{\watt}$ | $\qty{30}{\dBm}$ |
| Kabel und Stecker TX | $\qty{-1}{\dB}$ |
| Gewinn Sendeantenne | $\qty{+3}{\dBi}$ |
| EIRP | $\qty{+32}{\dBm}$ |
| Freiraumdämpfung ($\qty{2000}{\kilo\meter}$) | $\qty{-141,7}{\dB}$ |

<note>
* Beispiel: Downlink eines LEO-CubeSats im 2-m-Band, Frequenz $\qty{145,9}{\mega\hertz}$
* Stark vereinfacht: In der Praxis kommen Modulationsart, Datenrate, Empfängerrauschen und Rauschboden dazu
</note>

---

## Linkbudget: Empfangsseite

| l: Grösse | r: Wert |
| Gewinn Empfangsantenne | $\qty{+8}{\dBi}$ |
| Vorverstärker und Kabel RX | $\qty{+13}{\dB}$ |
| Leistung am Empfängereingang | $\qty{-88,7}{\dBm}$ |
| Empfängerempfindlichkeit | $\qty{-104}{\dBm}$ |
| *Linkmargin* | $\qty{+15,3}{\dB}$ |

<note>
* $\qty{32}{\dBm} - \qty{141,7}{\dB} + \qty{8}{\dB} + \qty{15}{\dB} - \qty{2}{\dB} = \qty{-88,7}{\dBm}$
* Vorverstärker $\qty{+15}{\dB}$, Kabel und Stecker RX $\qty{-2}{\dB}$
* Linkmargin: Reserve zwischen Empfangsleistung und Empfängerempfindlichkeit
</note>

---

## Antennen und Polarisation
* Richtung zum Satelliten ändert sich laufend
* Antennen mit geeignetem Gewinn und Richtwirkung
* Stark richtende Antennen nachführen
* Polarisation kann sich während des Überflugs drehen
* Lineare oder zirkulare Polarisation

<note>
* Polarisation dreht sich durch Bewegung und Lage des Satelliten
* Je nach Anwendung lineare oder zirkulare Polarisation
</note>

---

## Funknutzlasten
* *Linearer Transponder:* setzt einen ganzen Frequenzbereich um
  * Mehrere Signale gleichzeitig, z.B. SSB und CW
* *FM-Transponder:* ein einzelnes FM-Gespräch
* *Digipeater:* empfängt digitale Daten und sendet sie wieder aus
* *Bake:* sendet regelmässig definierte Signale

<note>
* Digipeater verarbeitet Datenpakete, linearer Transponder setzt nur das Spektrum um
* Bake zeigt: Satellit über dem Horizont? Dopplerverschiebung? Zustand der Nutzlast?
</note>

---

## Satellitenverfolgung
* Bahnelemente, z.B. *TLE* (Two-Line Elements)
* Tracking-Programme berechnen daraus:
  * Azimut und Elevation
  * AOS und LOS
  * Erwarteten Dopplereffekt
* Überflüge planen, Funkgerät und Antennen automatisch nachführen

<note>
* In der Schweiz befasst sich [AMSAT-HB](https://amsat-hb.org/) mit Amateurfunk über Satelliten
</note>
