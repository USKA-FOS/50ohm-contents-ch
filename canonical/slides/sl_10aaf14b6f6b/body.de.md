## Sicherheit bei Reparaturen

* Eigene Geräte zu reparieren ist für viele Funkamateure Ehrensache
* Sicherheit nicht vergessen – Schäden dürfen nicht vergrößert werden
* Tragen von Isolierhandschuhen in einer ausreichenden Schutzklasse
* Isoliertes Werkzeug verwenden

---
## Fehlersuche und Vorbereitung

* Reparatur beginnt immer mit der Fehlersuche
* Gerät wird zunächst vom Netz getrennt, bevor es geöffnet wird
* *Achtung*: Kondensatoren im Netzteil bleiben auch ohne Netzstrom geladen

---
## Gefährliche Spannungen

* Schaltnetzteile für Transistorendstufen können an Kondensatoranschlüssen Spannungen oberhalb der Netz-Nennspannung aufweisen
* Bei Röhrenendstufen ist die Spannung noch deutlich höher
* *Lebensgefahr!*

---
## Entladung der Kondensatoren

* Ohne Eingriffe baut sich die Ladung langsam ab – jedoch nicht schnell genug für die Sicherheit
* Direktes Kurzschließen der Kondensatoren ist gefährlich und kann zu tödlichen Stromschlägen oder Bränden führen

---
## Sichere Entladung mit Widerstand

* Entladung erfolgt mit einem hochohmigen, isolierten Widerstand – langsam und sicher
* Der Widerstand muss für Spannung und Leistung ausgelegt sein: $P = \frac{U^2}{R}$, bei $\qty{400}{\volt}$ und $\qty{100}{\kilo\ohm}$ sind es $\qty{1,6}{\watt}$
* Dauer: rund fünf Zeitkonstanten, bei $\qty{470}{\micro\farad}$ und $\qty{100}{\kilo\ohm}$ etwa 4 Minuten
* *Danach nachmessen, ob keine Spannung mehr anliegt!*

---
[question:AK201]
