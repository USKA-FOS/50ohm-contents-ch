## Unerwünschte Aussendungen durch Mischprodukte

<left>
[picture:243:a_unerwuenschte_aussendungen_bandpassfilter:Frequenzgang eines Bandpassfilters]
</left>
<right>
* Entstehen in der Frequenzaufbereitung von Sendern  
* Mischprodukte entstehen in Mischern  
* Bandpassfilter unterdrücken unerwünschte Signale  
</right>

---

[question:AJ208]

---

[question:AJ211]

---

[question:AJ209]

--- style="font-size: smaller;"

### Harmonische und Oberwellen

<left>
[picture:868:a_harmonische: Oberwellen (OW), Harmonische (Harm.) und Nebenaussendungen (NA)]
</left>
<right>
* Vielfache der Grundfrequenz eines Signals  
* Unterschied in Definition und Zählweise  
* 1. Harmonische = Grundfrequenz  
* 2. Harmonische = 1. Oberwelle  
* 3. Harmonische = 2. Oberwelle  
</right>
  
---

[question:AJ204]

---
#### Lösungsweg
* gegeben: $f = \qty{29,5}{\mega\hertz}$
* gegeben: $n = 3$
* gegeben: Radiobereich: $\qtyrange{87,5}{108,0}{\mega\hertz}$

<fragment>
$f \cdot n = \qty{29,5}{\mega\hertz} \cdot 3 = \qty{88,5}{\mega\hertz}$
</fragment>

---

[question:AJ203]

---
#### Lösungsweg
* gegeben: $f = \qty{7,20}{\mega\hertz}$
* gegeben: $n = 4$
* gesucht: 3. Oberwelle

<fragment>
$f \cdot n = \qty{7,20}{\mega\hertz} \cdot 4 = \qty{28,80}{\mega\hertz}$
</fragment>

---

### Entstehung von Oberwellen

<left>
[picture:106:a_unerwuenschte_aussendungen_uebersteuerung:Übersteuertes Signal]
</left>
<right>
* Ursache: Übersteuerung von Verstärkerstufen  
* Begrenzung der Amplituden-Spitzen führt zu Verzerrungen  
* Oberwellen treten auf, wenn Sinusform nicht ideal ist  
</right>

<note>
Oberwellen und Harmonische entstehen immer, wenn sich Abweichungen von der idealen Sinus-Kurve bilden.
</note>

---

[question:AJ207]

---

## Sperrkreise zur Unterdrückung

* Unterdrückung einzelner Oberwellen oder Harmonischer  
* Sperrkreis: Dämpft genau eine Frequenz maximal  
* Andere Frequenzen werden nahezu ungehindert durchgelassen  

---

[question:AJ210]

---

## Nebenaussendungen

* Tritt in unmittelbarer Nähe zum Sendesignal auf  
* Durch Filter schwer zu unterdrücken  
* Entstehung durch übersteuerte Mikrofonverstärkung  
* Verbreitert ungewollt das Sendesignal (Nebenaussendung, Nebenprodukte, "Splatter")  

---

[question:AJ219]

---

## Störungen durch unstabile Versorgungsspannung

* Schlechte Netzteile erzeugen Brummspannung  
* Kann zu AM-Aussendungen führen  
* NF-Einstreuungen beeinflussen Sender  
* Besonders bei älteren Sendern problematisch  

---

[question:AJ222]

---

[question:AJ223]

---

## Grenzwerte für Oberwellen und Nebenaussendungen

* Funkamateure müssen Grenzwerte einhalten
* Das BAKOM verweist auf die RIR1101, angelehnt an ETSI EN 301 783
* Zwei Frequenzbereiche mit unterschiedlichen Anforderungen

---

### Unter $\qty{30}{\mega\hertz}$

* Dämpfung mindestens $\qty{50}{\dB}$ gegenüber PEP
* Sobald die unerwünschte Aussendung $\qty{50}{\micro\watt}$ überschreitet

---
[question:AJ224]
---

### $\qtyrange{30}{1000}{\mega\hertz}$

* Dämpfung mindestens $\qty{70}{\dB}$ gegenüber PEP
* Sobald die unerwünschte Aussendung $\qty{50}{\micro\watt}$ überschreitet

---
[question:AJ225]
