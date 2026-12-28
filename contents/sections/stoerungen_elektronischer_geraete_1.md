Beim Betrieb von Sendern – insbesondere von leistungsstarken Sendern – kann es zu verschiedenen Beeinflussungen elektronischer Geräte und Anlagen kommen. Wie man sich bei solchen *störenden Beeinflussungen* verhält, haben wir im Abschnitt [sec:stoerungen_vermeiden] kennengelernt. Hier sehen wir uns die technischen Ursachen und Gegenmaßnahmen an. Grundsätzlich können elektronische Geräte auf zwei Arten beeinflusst werden:

- *Einstrahlung* liegt vor, wenn Hochfrequenz über die Empfangsantenne (Abbildung [ref:e_antenne_einstrahlung]) oder wegen eines ungenügend geschirmten Gehäuses (Abbildung [ref:e_direkteinstrahlung]) direkt in die Elektronik eines Gerätes gelangt und dort zu Beeinflussungen führt.
- *Einströmungen* liegen vor, wenn Hochfrequenz über Leitungen oder Kabel in ein Gerät gelangt wie z.B. über die Netzzuleitung, Antennenzuleitung, Lautsprecherkabel etc. (Abbildung [ref:e_einstroemung])

Diese Wege können einzeln oder zusammen auftreten. Sie zu kennen, erleichtert die Suche nach der Ursache und die Wahl der passenden Maßnahme.

<margin>
[picture:744:e_antenne_einstrahlung:Einstrahlung über die Empfangsantenne]
[picture:746:e_direkteinstrahlung:Direkteinstrahlung in ein Gerät]
[picture:747:e_einstroemung:Einströmung über Anschlussleitungen]
</margin>

<indepth>
Man unterscheidet:
  
- *Leitungsgebundene Störungen* – sie werden über elektrische Leitungen (z. B. Netz-, Signal- oder Datenleitungen) übertragen.
  
- *Feldgebundene (oder gestrahlte) Störungen* – sie breiten sich als elektromagnetische Wellen durch den freien Raum aus.
  
</indepth>

[question:EJ102]
[question:EJ101]

Auch beim gesetzeskonformen Betrieb eines Senders können bei Empfängern in unmittelbarer Nachbarschaft Beeinflussungen beim Empfang anderer Frequenzen auftreten. Durch hohe Sendeleistungen von Amateurfunkstationen sowie den Einsatz von Antennen mit hohem Gewinn können lokal und im Strahlungsbereich der Antennen sehr hohe Feldstärken auftreten. Diese können Empfänger und deren Empfangsstufen übersteuern, was zu einer Verringerung der Empfängerempfindlichkeit bis hin zur vollständigen Blockierung des Empfangs führen kann. Dies kann beispielsweise dazu führen, dass Garagentorsteuerungen nicht mehr wie gewohnt funktionieren. Bei einer Internetbox kann der Fernsehempfang unterbrochen werden. Oft werden auch LED-Leuchten, welche über kapazitive Sensoren gesteuert werden, von Aussendungen beeinflusst. Hierbei spricht man von *Übersteuerung* oder *störender Beeinflussung* von Geräten. 

[question:EJ106]
[question:EJ107]
[question:EJ103]
[question:EJ112]

---

Gegen störende Beeinflussungen helfen verschiedene Maßnahmen, wie zum Beispiel:

%- Reduzierung der Sendeleistung der Amateurfunkanlage % Das sollte das letzte Mittel sein!
- Abschirmung empfindlicher Geräte oder Leitungen
- Einbau von Filtern und Mantelwellensperren auf der Empfangsseite des Nachbarn
- Einrichtung einer wirksamen HF-Erdung
- Verwendung von Außenantennen für den Empfang

Diese Maßnahmen wollen wir im Folgenden genauer betrachten.

Treten in einer Empfangsanlage mehrere starke Empfangssignale gleichzeitig auf (z.B. durch den Empfang eines lokalen Senders eines anderen Funkdienstes und einer starken Amateurfunkstation in der Nachbarschaft) können im Empfänger unerwünschte Harmonische und deren Mischprodukte durch die Übersteuerung der Empfangsstufen des Empfängers entstehen. Dies nennt man *Intermodulation*. Durch Intermodulation werden *Phantomsignale* hervorgerufen, die nur bei Vorhandensein der beteiligten Signale entstehen.

[question:EJ120]

Selbst in einer abgeschalteten Stereoanlage können starke HF-Signale durch Gleichrichtung in der NF-Endstufe an nichtlinearen Bauteilen wie Transistoren zu hörbaren Geräuschen in den Lautsprechern führen. Auch korrodierte Kontakte zwischen Metallen (Metall-Oxide) haben die Eigenschaft, dass sie Gleichricht-Effekte durch Nichtlinearitäten bilden können. Hierdurch können bei Aussendungen der Amateurfunkstation unerwünschte Mischprodukte auf der Sende- oder der Empfangsseite entstehen, die zu einer störenden Beeinflussung des Fernseh- und Radioempfangs führen können.

[question:EJ113]
[question:EJ121]


Nicht alle störenden Beeinflussungen lassen sich durch Maßnahmen auf der Sendeseite beheben. Oft ist auch das beeinflusste Gerät selbst nicht für den jeweiligen Einsatzort geeignet, erfüllt geltende gesetzliche Vorgaben nicht oder Zuleitungen und Abschirmungen sind nicht ausreichend gegen hochfrequente Einstrahlungen oder Einströmungen dimensioniert. In solchen Fällen bietet es sich an, Betroffenen Maßnahmen vorzuschlagen, so dass die Probleme behoben werden können.

Eine mögliche Maßnahme besteht darin, HF-Baugruppen möglichst durch ein geschlossenes Metallgehäuse zu schirmen.

[question:EJ108]

Befindet sich eine Kurzwellen-Sendeantenne in der Nähe und parallel zu einer $\qty{230}{\volt}$-Wechselstromleitung, können Hochfrequenzströme in das Stromnetz eingekoppelt werden. Um Beeinflussungen im eigenen Haus möglichst gering zu halten, empfiehlt es sich, für Sendeantennen eine separate HF-Erdleitung zu verwenden. Den Unterschied zur Schutzerdung erklärt der Abschnitt [sec:schutzerdung_2].

[question:EJ109]
[question:EJ111]

Eine weitere Möglichkeit ist der *Einbau von Filtern in Zuleitungen von Geräten* sowie *Mantelwellen-Sperren (Verdrosselung)* von Zuleitungen.

Insbesondere Filter können auf der Seite des beeinflussten Gerätes (z. B. UKW- oder DAB+-Radio) in den Empfangspfad eingebaut werden. So kann beispielsweise ein Kurzwellensender (z. B. $\qty{28}{\mega\hertz}$) den DAB+-Empfang ($\qtyrange{174}{230}{\mega\hertz}$) beeinflussen. Durch den Einbau eines Hochpassfilters lässt sich der Einfluss des Amateurfunksendesignals deutlich verringern: Frequenzanteile unterhalb des Empfangsbereichs – in diesem Beispiel also die Kurzwelle – werden unterdrückt, sodass die Empfangsstufen des Geräts nicht mehr übersteuert werden.

[question:EJ116]
[question:EJ117]

Oft wird das Sendesignal einer Amateurfunkstation in örtlicher Nähe zu anderen Geräten über den Schirm von Koaxialkabeln oder Zuleitungen in gestörte Empfänger oder Geräte eingekoppelt. Wenn es hierbei zu Beeinflussungen kommt, sollte auf den Zuleitungen zum beeinflussten Gerät eine sog. *Mantelwellensperre* installiert werden. Eine Mantelwellensperre blockiert *Gleichtaktströme* auf dem Mantel und dem Innenleiter des beeinflussten Gerätes. Als Mantelwellensperren werden typischerweise Ringkerne oder Klappringkerne aus Ferrit verwendet. Eine weitere Möglichkeit, um Beeinflussungen bei Steuerleitungen von elektrischen Anlagen und Geräten zu vermeiden ist die Verwendung von geschirmten Steuerkabeln (z.B. bei Türsprechanlagen, Telefonleitungen etc.)

[question:EJ118]
[question:EJ119]
[question:EJ115]
[question:EJ114]

%Auch schlechte Empfangsverhältnisse auf Seiten des beeinflussten Gerätes (z.B. TV-Zimmerantenne für Empfang) können leichter zu Beeinflussungen im %Empfang führen. Eine mögliche Gegenmaßnahme wäre die Verwendung einer Außenantenne ggf. mit entsprechenden Vorfiltern.

%[question:EJ123]
