--- style="font-size: 0.8em;"

## Shannon-Hartley-Gesetz

* Welche Datenübertragungsrate erreichbar ist, hängt von der nutzbaren Bandbreite und dem Signal-Rausch-Verhältnis ab.
* Aus diesen beiden Größen kann mit dem Shannon-Hartley-Gesetz die theoretisch maximal erreichbare Datenübertragungsrate für einen Übertragungskanal berechnet werden:

$C=B \cdot \log_2 \left(1+{\dfrac{P_\text{S}}{P_\text{N}}}\right) \unit{\bit\per\second}$

---

## Merkhilfe: SNR von 0 dB

* Ein leicht zu merkender Wert stellt sich bei einem Signal-Rausch-Verhältnis von $\qty{0}{\dB}$ ein.
* Hier entspricht die Bandbreite in Hertz genau der maximal erreichbaren Datenrate in $\unit{\bit\per\second}$.

---
[question:AE416]

---

## Abschätzen statt Rechnen

* Schlechtere Signal-Rausch-Verhältnisse ermöglichen entsprechend geringere Datenraten, bessere Signal-Rausch-Verhältnisse größere Datenraten.
* Da die Rechnungen dazu recht komplex sind, wurden die Prüfungsfragen so gestaltet, dass man das Ergebnis leicht abschätzen kann.

---
[question:AE417]
---
#### Lösungsweg

Bei einem SNR von $\qty{0}{\dB}$ entspricht die Bandbreite in $\unit{\hertz}$ genau der maximal erreichbaren Datenrate in $\unit{\bit\per\second}$, also $\qty{2,7}{\kilo\bit\per\second}$.

---
[question:AE418]
---
#### Lösungsweg

Bei einem SNR von $\qty{0}{\dB}$ entspricht die Bandbreite in $\unit{\hertz}$ genau der maximal erreichbaren Datenrate in $\unit{\bit\per\second}$, also $\qty{10}{\mega\bit\per\second}$.

---
[question:AE420]
---
#### Lösungsweg

Bei einem SNR von $\qty{-20}{\dB}$ muss die maximal erreichbare Datenrate kleiner als $\qty{2,7}{\kilo\bit\per\second}$ sein. Es kann nur $\qty{39}{\bit\per\second}$ richtig sein.

---
[question:AE419]
---

#### Lösungsweg

Bei einem SNR von $\qty{30}{\dB}$ muss die maximal erreichbare Datenrate größer als $\qty{10}{\mega\bit\per\second}$ sein. Es kann nur $\qty{100}{\mega\bit\per\second}$ richtig sein.


