% Frequenzabhängigkeit des Personenschutzabstands:

Das [Bundesamt für Umwelt (BAFU)](https://www.bafu.admin.ch/de/elektrosmog-grenzwerte) informiert auf seiner Seite über die Grenzwerte zum Schutz vor nichtionisierender Strahlung. Zur biologischen Wirkung von hochfrequenten Feldern auf den menschlichen Körper gilt:
  
* Hochfrequente elektromagnetische Felder werden vom Körper aufgenommen.
* Die Stärke der Energieabsorption hängt von der Stärke und der Frequenz der elektromagnetischen Felder ab.
* Eindeutig nachgewiesen sind Kraftwirkungen und eine Wärmewirkung der hochfrequenten Felder.
* Die Wärmewirkung ist ausschlaggebend für mögliche gesundheitliche Wirkungen beim Menschen.

% Entfernte deutsche Quelle: [Bundesamt für Strahlenschutz](https://50ohm.de/bfs)

Wichtig für die Beantwortung der Frage ist hier Punkt 2, die *Energieabsorption des menschlichen Körpers ist frequenzabhängig*.

[question:EK101]

% Zeitabhängigkeit des Personenschutzabstand:

---

<tip>
Die Grenzwerte müssen für die Prüfung nicht auswendig gelernt werden und werden in der Prüfung immer in der Frage genannt.
</tip>

In der [Verordnung über den Schutz vor nichtionisierender Strahlung (NISV)](https://www.fedlex.admin.ch/eli/cc/2000/38/de) sind im Anhang 2 die Immissionsgrenzwerte festgelegt. Dabei gilt:

* Massgebend ist der Effektivwert der Feldstärke, quadratisch gemittelt über die festgelegte *Mittelungsdauer* (vgl. Abbildung [ref:e_grenzwerte_avg]). Sie beträgt von $\qty{100}{\kilo\hertz}$ bis $\qty{10}{\giga\hertz}$ *6 Minuten*, bei höheren Frequenzen ist sie kürzer.
* Bei gepulsten Signalen gilt zusätzlich ein Grenzwert für den während der Pulsdauer gemittelten Effektivwert, z. B. $\qty{900}{\volt\per\meter}$ im Bereich $\qtyrange{10}{400}{\mega\hertz}$.

% Entfernte deutsche Quelle: [Verordnung über elektromagnetische Felder (26. BImSchV)](https://50ohm.de/BImSchV) mit den Abbildungen 980 (Momentaner Spitzenwert) und 981 (Gepulste Felder)

<margin>
[picture:979:e_grenzwerte_avg:Immissionsgrenzwerte der elektrischen Feldstärke nach NISV, Anhang 2 (Effektivwert, gemittelt über die Mittelungsdauer)]
</margin>


Im Amateurfunk wird meist nicht ständig gesendet. Durch die Mittelung werden Sendepausen berücksichtigt. Ein wichtiger Grenzwert ist $\qty{28}{\volt\per\meter}$, der für den Bereich von $\qtyrange{10}{400}{\mega\hertz}$, also eine Vielzahl von Amateurfunkbändern gültig ist und in einigen folgenden Prüfungsfragen zum Personenschutz vorkommt.



[question:EK109]

---

Wann braucht es eine NIS-Immissionsberechnung? Die Immissionsgrenzwerte kennen keine Leistungsschwelle. Sie müssen überall eingehalten sein, wo sich Menschen aufhalten können (NISV Art. 13). Zum Bau einer Antenne gehört deshalb immer eine Immissionsberechnung, auch bei einer Station mit $\qty{100}{\watt}$ an einem Dipol. Für eine Antenne, die nur für wenige Stunden aufgebaut wird, ist sie ebenfalls sinnvoll, denn auch dort können sich Menschen in der Nähe aufhalten.

Die Schwelle von $\qty{6}{\watt}$ ERP spielt nur beim strengeren *Anlagegrenzwert* eine Rolle. Er muss an Orten mit empfindlicher Nutzung zusätzlich eingehalten werden, wenn eine Anlage mit mehr als $\qty{6}{\watt}$ ERP mindestens 800 Stunden pro Jahr sendet (NISV Anhang 1, Ziffer 71). Das ist im Amateurfunk nur selten der Fall (siehe Abschnitt [sec:effektive_strahlungsleistung_erp_1]).

[question:VT001]
[question:VT002]
[question:VT004]
[question:VT005]
