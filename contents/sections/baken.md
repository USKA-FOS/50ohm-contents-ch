Eine "Funkbake" (englisch: beacon) ist eine automatisch arbeitende Amateurfunk-Sendeanlage, die kontinuierlich oder in regelmässigen Abständen definierte Signale aussendet. Sie dient insbesondere zur Beobachtung der Ausbreitungsbedingungen, zur Beurteilung der Empfangbarkeit und für technische Messungen. Funkbaken gibt es auch an Bord von Amateurfunksatelliten. Bei Amateurfunksatelliten haben Baken zusätzlich oft eine wichtige Funktion zur Identifikation und Überwachung des [sec:satelliten] und zur Übermittlung von Telemetrie.

Funkbaken senden in der Regel auf einer festgelegten Frequenz und können an festen Standorten oder auf beweglichen Plattformen, beispielsweise Satelliten, betrieben werden. Da ihre Empfangbarkeit stark von den wechselnden Ausbreitungsbedingungen des jeweiligen Funkbandes abhängt, kann eine Bake als Indikator für die aktuellen Ausbreitungsbedingungen auf dem Ausbreitungsweg zwischen Bake und Empfangsort dienen.

Kann man z. B. auf Kurzwelle eine Bake aus Südamerika gut empfangen, ist dies ein Hinweis darauf, dass die Ausbreitungsbedingungen für Funkverbindungen in diese Richtung günstig sein können.

Aurora-Baken im VHF-Bereich können Hinweise darauf geben, ob aktuell Aurora-Ausbreitung vorliegt und damit DX-Verbindungen in Richtung Skandinavien möglich sind. Mit bekannten Baken auf den VHF-, UHF- und SHF-Bändern kann man beispielsweise die Empfangsanlage überprüfen und feststellen, ob eine Richtantenne korrekt ausgerichtet ist. Baken dienen auch der Überprüfung von Empfängerempfindlichkeit, Signalpegel und Frequenzgenauigkeit.

<indepth>
Weitere Möglichkeiten zur Beobachtung der Ausbreitungsbedingungen

Neben Funkbaken gibt es heute weitere Systeme, mit denen sich die aktuellen Ausbreitungsbedingungen beobachten lassen. Dazu gehören beispielsweise 

- [PSK Reporter](https://pskreporter.info/pskmap.html) und das 

- [Reverse Beacon Network](https://www.reversebeacon.net/).

Diese Systeme sind keine Funkbaken. Sie sammeln automatisch Empfangsberichte bzw. Informationen über erkannte Aussendungen von Amateurfunkstationen und stellen diese nahezu in Echtzeit auf einer Landkarte dar.

Auch [WSPR](https://www.wsprnet.org/drupal/wsprnet/map) wird häufig zur Untersuchung der Ausbreitungsbedingungen eingesetzt. Dabei werden sehr schwache, standardisierte Signale ausgesendet, die von zahlreichen automatisch betriebenen Empfangsstationen empfangen und ausgewertet werden.

Eine ausführliche Beschreibung dieser Systeme würde den Umfang dieses Kapitels überschreiten. Sie sind jedoch im praktischen Funkbetrieb nützliche Ergänzungen zur Beobachtung der aktuellen Ausbreitungsbedingungen.
</indepth>

<tip>
Wo sind *VHF-, UHF- und SHF-Baken* zu finden? 
  
Für die Schweiz bietet die USKA eine [Übersicht über Bakenfrequenzen](https://uska.ch/de/download/baken-schweiz-liechtenstein-hb9mdp-stand-16-11-2025/) an.
</tip>

[question:BE409]

---

Das Internationale Bakenprojekt [IBP](https://www.ncdxf.org/beacon/) besteht aus einer größeren Anzahl von Baken, die in mehreren Ländern auf allen Kontinenten verteilt sind. Die einzelnen Baken senden in einem festgelegten zeitlichen Ablauf nacheinander auf den fünf IBP-Bakenfrequenzen, wobei jede Bake auf jeder Frequenz etwa 10 Sekunden lang sendet. Dadurch lässt sich schnell beurteilen, wie gut die aktuellen Ausbreitungsbedingungen auf dem jeweiligen Band sind.

In den IARU-Bandplänen sind spezielle Frequenzbereiche für Baken vorgesehen. Diese Bakenfrequenzbereiche sollten nicht für normalen Funkverkehr verwendet werden. In der Tabelle [ref:n_baken_frequenzbereiche] sind die im IARU-Region-1-Bandplan vorgesehenen Bakenbereiche der Kurzwellenbänder aufgeführt.

<margin>
 *Bakenfrequenzbereiche der Kurzwellenbänder*

| l: Band | X: Frequenzbereich | IBP-Frequenz  |
| $\qty{10}{\meter}$ | $\qtyrange{28190}{28225}{\kilo\hertz}$ | $\qty{28.200}{\mega\hertz}$ |
| $\qty{12}{\meter}$ | $\qtyrange{24929}{24931}{\kilo\hertz}$ | $\qty{24.930}{\mega\hertz}$ |
| $\qty{15}{\meter}$ | $\qtyrange{21149}{21151}{\kilo\hertz}$ | $\qty{21.150}{\mega\hertz}$ |
| $\qty{17}{\meter}$ | $\qtyrange{18109}{18111}{\kilo\hertz}$ | $\qty{18.110}{\mega\hertz}$ |
| $\qty{20}{\meter}$ | $\qtyrange{14099}{14101}{\kilo\hertz}$ | $\qty{14.100}{\mega\hertz}$ |
[table:n_baken_frequenzbereiche:Bakenfrequenzbereiche gemäß IARU-Bandplan und IBP-Frequenzen]
</margin>

% [question:BE410]
% [question:VD119]

% Änderungen im Review
% Fehlerkorrekturen und Präzisierungen 
% Vertiefung Reverse Beacon Network, pskreporter und WSPR
