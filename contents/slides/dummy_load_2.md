---
## Dummy-Load im HF-Bereich

<left>
[picture:47:a_dummy_load:Dummy-Load aus mehreren Widerstandsketten]
</left>
<right>
* Besteht oft aus mehreren Teilwiderständen für bessere Kühlung und Belastbarkeit
* Widerstände können parallel, in Reihe oder kombiniert geschaltet werden
</right>
---

* Identische Widerstandswerte sorgen für gleichmäßige Verteilung der Verlustleistung
* Berechnung erfolgt nach dem ohmschen Gesetz und den Regeln für Reihen- und Parallelschaltungen

---
[question:AI601]

--- style="font-size: smaller;"
#### Lösungsweg
<left>
* gegeben: $R = \qty{150}{\ohm}$
* gegeben: $N_\mathrm{S} = 4$ (in Reihe je Zweig)
* gegeben: $P_R = \qty{1}{\watt}$
</left>
<right>
* gegeben: $R_\mathrm{ges} = \qty{50}{\ohm}$
* gesucht: Anzahl $n$ der Widerstände, $P$
</right>

<fragment>
Anzahl paralleler Zweige aus $R_\mathrm{ges} = \frac{N_\mathrm{S}}{N_\mathrm{P}} \cdot R$:
$N_\mathrm{P} = \frac{N_\mathrm{S} \cdot R}{R_\mathrm{ges}} = \frac{4 \cdot \qty{150}{\ohm}}{\qty{50}{\ohm}} = 12$
$n = N_\mathrm{S} \cdot N_\mathrm{P} = 4 \cdot 12 = 48$
</fragment>
<fragment>
$P = n \cdot P_R = 48 \cdot \qty{1}{\watt} = \qty{48}{\watt}$
</fragment>

---
### Dummy-Load mit Messausgang

* Kann zur indirekten Messung der Ausgangsleistung eines Senders verwendet werden
* Spitzenwertgleichrichter wandelt HF-Spannung in Gleichspannung um

---
[question:AI602]

---
### Messung der HF-Ausgangsleistung über Spannungsteiler

* Dummy-Load mit Anzapfung ermöglicht grobe Leistungsbestimmung
* HF-Teilspannung wird über Spannungsteiler-Verhältnis berechnet
* Messung mit HF-Tastkopf und Multimeter möglich

---
[question:AI603]

