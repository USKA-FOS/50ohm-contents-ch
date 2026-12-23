Im Abschnitt [sec:dipol] haben wir uns mit dem Dipol als Grundform aller Antennen beschäftigt. Der Halbwellendipol strahlt Funkwellen senkrecht zur Drahtrichtung ab. Andere Antennenformen können ihre Funkwellen je nach Bauform bevorzugt in eine oder mehrere Richtungen abstrahlen und dafür weniger in andere Richtungen:
* Eine Groundplane-Antenne strahlt in alle Himmelsrichtungen nahezu gleichmäßig ab, aber nicht nach oben oder unten.
* Bei einer Yagi-Uda-Antenne werden die Funkwellen wie bei einer Taschenlampe in einem Strahl nach vorn gebündelt und in alle anderen Richtungen reduziert.

---

<law>
Die Grenzwerte, die eine Sendeanlage einhalten muss, sind in der Verordnung über den Schutz vor nichtionisierender Strahlung
([NISV](https://www.fedlex.admin.ch/eli/cc/2000/38/de)) festgelegt. Die *NISV* ist ziemlich umfangreich und betrifft auch die kommerziellen Funkdienste. Deshalb ist hier das für Amateurfunkanlagen relevante zusammengefasst:

*Grenzwerte für Amateurfunkanlagen* 

Amateurfunkanlagen müssen die *Immissionsgrenzwerte* der NISV einhalten. Je nach Frequenz liegen diese zwischen $\qty{28}{\volt\per\meter}$ und $\qty{87}{\volt\per\meter}$.
Zur Berechnung der einzuhaltenden Abstände gibt es im Mitgliederbereich der USKA geeignete Programme bzw. Excel-Tabellen:

[Hilfsmittel zur NISV-Berechnung](https://uska.ch/de/mitglieder/antennen/emissions-berechnung/)

[Jetzt Mitglied der USKA werden!](https://uska.ch/de/uska-beitreten/)

Darüber hinaus ist *kein Anlagegrenzwert* einzuhalten, solange die Betriebsdauer *unter 800 Stunden pro Jahr* liegt. Dies ist bei Amateurfunkanwendungen praktisch immer der Fall. Sendet eine Anlage ausnahmsweise doch mehr, so muss sie an Orten mit empfindlicher Nutzung (OMEN) einen Anlagegrenzwert einhalten. Dieser beträgt bei Langwellen- und Mittelwellensendern $\qty{8,5}{\volt\per\meter}$ und für alle übrigen Frequenzbänder $\qty{3,0}{\volt\per\meter}$.
[Quellenangabe](https://www.bafu.admin.ch/de/amateurfunk-als-elektrosmog-quelle)

Als *Orte mit empfindlicher Nutzung* (OMEN) gelten Orte, an denen sich Personen regelmässig während längerer Zeit aufhalten.
</law>

---

Die Grenzwerte der NISV muss eine Sendeanlage in jede Richtung einhalten. Wenn in einem bestimmten Abstand von der Antenne die Grenzwerte in die Richtung eingehalten werden, in die sie am stärksten abstrahlt, dann wird sie die Grenzwerte im gleichen Abstand auch in alle anderen Richtungen einhalten. Daher interessiert uns besonders die Richtung der stärksten Abstrahlung. Diese wird als *Hauptstrahlrichtung* bezeichnet.

---

Wie stark eine Antenne in ihre Hauptstrahlrichtung abstrahlt, wird durch den *Gewinnfaktor* bezogen auf den Halbwellendipol ausgedrückt. Dieser gibt an, wieviel besser eine Antenne im Vergleich zu einem Halbwellendipol in die jeweilige Hauptstrahlrichtung abstrahlt. Ein Gewinnfaktor von $\num{2}$ gegenüber dem Halbwellendipol bedeutet beispielsweise, dass eine Antenne in die Hauptstrahlrichtung doppelt so stark abstrahlt wie ein Halbwellendipol in seine Hauptstrahlrichtung.

<indepth>
% TODO: Editionsspezifisch machen
Anstelle des Gewinnfaktors von Antennen wird häufig der "Gewinn in Dezibel ($\unit{\dB}$)" angegeben. Mit der Einheit Dezibel beschäftigt sich der Kurs im Abschnitt [sec:dezibel_1].
</indepth>

---

Um nun anzugeben, wieviel eine konkrete Antenne in die Hauptstrahlrichtung abstrahlt wenn man eine bestimmte Sendeleistung eingibt, multipliziert man die Sendeleistung mit dem auf den Halbwellendipol bezogenen Gewinnfaktor. Dann erhält man die *effektive Strahlungsleistung*, die meist als ERP (vom englischen "effective radiated power") abgekürzt wird. Geben wir beispielsweise eine Sendeleistung von $\qty{5}{\watt}$ in eine Antenne mit einem Gewinnfaktor von $\num{2}$ gegenüber dem Halbwellendipol, dann ergibt sich eine Strahlungsleistung von $\qty{10}{\watt}$ ERP.

<margin>
Man kann sich die effektive Strahlungsleistung (ERP) auch so vorstellen: Es ist die Leistung, die man in einen Halbwellendipol einspeisen müsste, damit dieser in seiner Hauptstrahlrichtung genauso stark abstrahlt wie die betrachtete Antenne.
</margin>

Richtantennen können viel größere Gewinnfaktoren haben. Eine Yagi-Uda-Antenne aus 9 Elementen kann beispielsweise leicht einen Gewinnfaktor von $\num{10}$ oder mehr gegenüber dem Halbwellendipol erreichen. Gibt man in eine solche Antenne z. B. $\qty{100}{\watt}$ ein, beträgt die Strahlungsleistung bereits $\qty{1000}{\watt}$ ERP oder mehr!

[question:NG401]
