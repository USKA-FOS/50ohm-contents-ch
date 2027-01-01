%EVT: Info an Review: Gewisse Inhalte (Anruffrequenz, SSB-Telefonie) wurden aus dem bisherigem Kapitel 2.16 hierhin verschoben. Die weiteren Inhalte sind neu dazu gekommen. 

<margin>
**Bezugsquelle:** <br/> Bandpläne der IARU Region 1 (in englischer Sprache) abrufbar bei [IARU-R1, Webseite 'Band plans'](https://www.iaru-r1.org/on-the-air/band-plans/)
</margin>

In diesem Abschnitt geht es unter anderem um die Bandpläne jener zwei Amateurfunkbänder, die du vermutlich ab deinem ersten Tag als frisch gebackener Funkamateur nutzen wirst - das 2m-Band und das 70cm-Band:
- sie werden gerne für lokale und regionale Funkkontakte genutzt;
- fast jedes Handfunkgerät und fast jedes in einem Auto eingebaute Funkgerät kann mindestens auf diesen zwei Bändern senden und empfangen;
- viele Relais sind auf diesen zwei Bändern vorhanden;
- beide Bänder sind allen Funkamateuren zugänglich, auch jenen mit der Novice-Lizenz.

Deshalb lohnt es sich, die zugehörigen Bandpläne näher zu betrachten (vgl. Abbildungen [ref:n_iaru_bandplan_2m] und [ref:n_iaru_bandplan_70cm]):

----

<margin>

**Begriffe:**
- **VHF** steht für *Very High Frequency* und bezeichnet den Frequenzbereich mit Wellenlängen von 1 m bis 10 m
- **UHF** steht für *Ultra High Frequency* und bezeichnet den Frequenzbereich mit Wellenlängen von 10 cm bis 1 m.

Diese Bezeichnungen werden im Abschnitt [sec:frequenzspektrum] näher betrachtet.

</margin>

**Anruf-Frequenzen**

Bei den Bandplänen zu den VHF-Bändern (6m-, 4m- und 2m-Band) und UHF-Bändern (70cm-, 23cm- und 13cm-Band) gibt es für gewisse Sprechfunk-Modi sogenannte «Anruffrequenzen» (im IARU-Bandplan mit "calling" bezeichnet). Konkret gibt es:

- FM-Sprechfunk (im IARU-Bandplan als «FM calling» bezeichnet)
- Digitale Telefonie («digital voice calling»)

Bei FM-Sprechfunk handelt es sich um ein analoges Übertragungsverfahren. Digitale Telefonie fasst alle digitalen Übertragungsverfahren für den Sprechfunk zusammen. Den technischen Unterschied zwischen analog und digital sowie zwischen verschiedenen Übertragungsverfahren werden wir noch im weiteren Verlauf des Kurses behandeln.

---

<tip>
Wenn du in naher Zukunft die Amateurfunkprüfung bestanden hast, solltest du folgende zwei **Anruffrequenzen für FM-Sprechfunk** auswendig kennen:
- im 2m-Band: 145,500 MHz
- im 70cm-Band: 433,500 MHz
</tip>

Anruffrequenzen sollten grundsätzlich für Anrufe freigehalten werden, d. h. sobald nach einem Anruf eine Verbindung hergestellt wurde, soll man sich auf eine andere Frequenz verständigen und die Funkverbindung dort fortsetzen. Dazu genügt es, auf eine freie Frequenz in der näheren Umgebung dieses Frequenzsegments zu wechseln, die mindestens eine Bandbreite von der Anruffrequenz entfernt ist.

---

<margin>
[photo:102:n_iaru_bandplan_2m:IARU-Bandplan $\qty{2}{\meter}$]

[photo:103:n_iaru_bandplan_70cm:IARU-Bandplan $\qty{70}{\centi\meter}$]
</margin>

**SSB-Sprechfunk ohne Anruffrequenz**

Für ein weiteres Übertragungsverfahren, den analogen SSB-Sprechfunk, ist es ein wenig anders geregelt. Hier ist keine Anruffrequenz vorgesehen, sondern ein «Aktivitätszentrum» (wie im Abschnitt [sec:iaru_bandplan_2m] kennengelernt). Mit diesem Begriff sind hier zwei Aussagen verknüpft: zum einen muss die genannte Frequenz nicht für Anrufe freigehalten bzw. wieder freigegeben werden. Zum anderen ist dies die Empfehlung in der näheren Umgebung dieser Frequenz einen Gesprächspartner zu suchen, egal ob als rufende Station (d.h. ich setze mich auf eine freie Frequenz und rufe CQ) oder als suchende Station (d.h. ich suche dieses Bandsegment ab, ob ich jemanden CQ rufen höre und antworte ihm dann).

**Diverse Bandsegmente mit exklusiver Nutzung**

Typisch für die Bandpläne des 2m- und 70cm-Bandes (und teilweise auch der anderen VHF- und UHF-Bandpläne) ist, dass es diverse Bandsegmente hat, die exklusiv für eine Nutzung reserviert sind:

- Kommunikation über Relais
- Kommunikation über Amateurfunk-Satelliten bzw. Kommunikationssatelliten, die unter anderem auch eine Amateurfunk-Nutzlast haben.
- Weltraum-Kommunikation

Für die Kommunikation über Relais (engl. *repeater*) gibt es jeweils zwei Bandsegmente: Im Segment «repeater output» soll man nur hören, weil dort die Relais senden. Und im Segment «repeater input» soll man nur dann senden, wenn man gezielt über ein bestimmtes Relais kommunizieren will. Dazu muss man sich im Empfangsgebiet dieses Relais befinden und die Eingabefrequenz und ggf. den Subaudioton kennen. All dies wird in Abschnitt [sec:relaisfunkstellen] im Detail erklärt. Jegliche anderen Aussendungen sind unerwünscht.

Für die Kommunikation über Satelliten gibt es Segmente, die «satellite uplink», «satellite downlink» oder «satellite exclusive» heissen. Auch hier soll man diese Frequenzen nur nutzen, wenn man über einen bestimmten Satelliten kommunizieren will und dessen Uplink- und Downlink-Frequenz kennt, die geeignete Ausrüstung besitzt und die Überflugszeiten kennt.

Der Segmentbereich «Space Communication» ist für Amateurfunkstationen reserviert, die sich im Weltraum (engl. *space*) befinden. Zum Beispiel die Astronauten der ISS nutzen diesen Frequenzbereich für Amateurfunkverbindungen.

Und auch in den VHF- und UHF-Bändern gibt es vereinzelt Segmente, die für Baken reserviert sind. Dies wurde bereits in Abschnitt [sec:iaru_bandplan_2m] behandelt.

<margin>
**Abkürzung 'MGM' im Bandplan:** <br/> MGM steht für «Machine Generated Mode» (maschinell erzeugte Betriebsarten) und bezeichnet Betriebsarten, die mittels Computer bei der sendenden Station generiert und mittels Computer bei der empfangenden Station decodiert werden (Dieser Computer ist v.a. bei älteren Funkgeräten mit dem Funkgerät verbunden, bei neueren Funkgeräten oft auch im Funkgerät integriert). Typische Beispiele von MGM sind die Betriebsarten RTTY, PSK31, Olivia, MSK144, JT65, FT8, FT4, JTTY usw.
</margin>
