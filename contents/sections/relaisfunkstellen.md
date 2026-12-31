Ein Relais ermöglicht eine größere Reichweite als dies bei direkter Verbindung zwischen zwei Amateurfunkstationen oftmals möglich ist. Relais werden meist an exponierten Standorten, z. B. auf Berggipfeln, Hochhäusern, Kirch- und sonstigen Türmen, errichtet. Es gibt auch Relais in Satelliten, die um die Erde kreisen. 

Ist zum Beispiel ein Berg zwischen zwei Funkstationen, so ist es unmöglich, durch den Berg hindurchzusenden. Ein Relais auf dem Berggipfel ermöglicht es trotzdem, eine Verbindung aufzubauen, da beide Stationen das Relais direkt erreichen können.

<margin>
[picture:648:n_relaisfunkstellen_aufbau:Schematische Darstellung einer Relaisfunkstelle mit Nutzern]
</margin>

Aufbau und Funktion eines terrestrischen Relais sind im Bild [ref:n_relaisfunkstellen_aufbau] schematisch dargestellt. Senden und Empfangen erfolgt auf unterschiedlichen Frequenzen. Das Zahlenbeispiel stammt vom Relais auf dem Üetliberg ZH.

---

<law>
Direktlink zum eGov zur [Meldeseite](https://www.egov.swiss/de/amateurfunk/spezielle-frequenznutzung-detail)

Merkblatt Amateurfunk des BAKOM; Kapitel 1.3: [Betrieb von unbedienten Stationen](https://www.bakom.admin.ch/dam/de/sd-web/o7l5gAQXyfUB/Merkblatt%20Amateurfunk_DE.pdf#page=4) (Seite 4)

VNF, [Art. 44](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_44) Abs. 2: Unbediente Amateurfunkanlagen dürfen nur von Amateurfunkvereinen in Betrieb genommen werden.
</law>

In der Schweiz dürfen nur Amateurfunkvereine Relais betreiben, weil nur sie unbediente Stationen betreiben dürfen.

Amateurfunkvereine, die eine unbediente Station errichten möchten, unterliegen der Meldepflicht an das BAKOM (Registrierung). Diese muss vor der Inbetriebnahme beim BAKOM eingeholt werden.
Um eine störungsfreie Frequenznutzung der unbedienten Anlage sicherzustellen, empfiehlt es sich vorgängig eine Frequenzkoordination durchzuführen. Hierfür kann sich der Verein an die USKA wenden (Kontakt: [qrg@uska.ch](mailto:qrg@uska.ch)), die ihn auf freiwilliger Basis dabei unterstützt. Danach kann er die Meldung beim BAKOM über das eGov-Portal durchführen.
% Sollte das auf die "einführende Infoseite" fernbediente_automatische_stationen?
[question:VN007]



%Das Rufzeichen eines Relais beginnt gemäß [Rufzeichenplan](https://50ohm.de/rzp) in der Regel mit DB0, DM0 oder DO0.

%TODO: Rufzeichenplan helvetisieren - falls es das überhaupt gibt

%Die amtliche Definition von Repeatern liest sich etwas trockener: *"Relaisfunkstelle": eine fernbediente Amateurfunkstelle (auch in Satelliten), die empfangene Amateurfunkaussendungen, Teile davon oder sonstige eingespeiste oder eingespeicherte Signale fern ausgelöst aussendet und dabei zur Erhöhung der Erreichbarkeit von Amateurfunkstellen dient*
%Die folgende Frage zu dieser Definition lässt sich aber auch gut im Ausschlussverfahren lösen, wenn man folgendes weiß:
%* Relais werden nicht mit persönlichen Rufzeichen betrieben.
%* Relais sind üblicherweise nicht ständig besetzt.
%* Relais müssen nicht zwingend an geografisch exponierten Standorten betrieben werden.
%[question:VD118]
% gibt es dazu eine HB Rechtgrundlage? 

---
% ARK: Ablagen mit der Relaisliste der USKA abgeglichen (Tabelle vom 17.12.2026).
Relais werden auch als Repeater oder als Relaisfunkstellen bezeichnet. Man kann sie daran erkennen, dass sie regelmäßig ihr Rufzeichen aussenden, z. B. HB9UF beim Relais auf dem Üetliberg. 

Ein Relais empfängt auf seiner Eingabefrequenz das Signal einer Amateurfunkstation und sendet es zeitgleich auf seiner Ausgabefrequenz aus. Damit der Sender des Relais den eigenen Empfänger nicht stört, sind Sende- und Empfangsfrequenz in der Regel unterschiedlich. Den Abstand zwischen Sende- und Empfangsfrequenz nennt man Frequenzablage oder auch einfach nur Ablage. Die in der Schweiz üblicherweise verwendeten Ablagen findest du in der Tabelle [ref:n_relaisfunkstellen_ablage].

<margin>
| r: Band | X: Ablage |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{6}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ oder $\qty{35}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Frequenzablage]
</margin>

Beispielsweise werden die Frequenzen des $\qty{70}{\centi\meter}$-Relais HB9UF auf dem Pilatus so angegeben:
* Eingabefrequenz: $\qty{431,200}{\mega\hertz}$
* Ablage: $\qty{-7,600}{\mega\hertz}$
* Ausgabefrequenz: $\qty{438,800}{\mega\hertz}$

[question:BE401]
[question:BE402]
[question:BE403]

<indepth>
Einige Relais arbeiten auch im sogenannten *Crossband-Betrieb*. Das bedeutet: Eine Station sendet und empfängt auf einem Band (z. B. $\qty{70}{\centi\meter}$), eine andere Station auf dem gleichen Relais, aber auf einem anderen Band (z. B. $\qty{2}{\meter}$). Die Relaissteuerung vermittelt die Gespräche auf die beiden Bänder. Es kann auch eine Umsetzung der Sendeart erfolgen, beispielsweise von SSB auf FM.
</indepth>

Ein Relais, das nicht Sprache sondern Daten übermittelt, wird Digipeater genannt. Ein Digipeater ist in der Lage, Datenpakete zu empfangen und wieder auszusenden. Hierbei ist die Besonderheit, dass die Aussendung nur in Teilen oder zeitversetzt geschehen kann. Ebenso können Datenpakete wiederholt oder einzelne Datenfelder geändert werden.

[question:NF118]

---

<margin>
Das Bild zeigt die Montage einer Uplink-Antenne auf dem Campus in Windisch für das Relais Pilatus der [UHF-Gruppe](https://hb9uf.ch) der USKA.

[photo:1000:nea_linkstrecken_antenne_Pilatus:Wartungsarbeiten auf dem Campus Windisch,HB9DWW und HB9ZGF bei der Montage der "Echolink" Uplink-Antenne für das Relais Pilatus]
</margin>


Bevor man über ein Relais den Funkbetrieb aufnehmen kann, muss man seine technischen Besonderheiten und Parameter kennen. Für bestimmte Relais sind zusätzlich zur Frequenz noch weitere Einstellungen am eigenen Transceiver notwendig, um einen störungsfreien Betrieb zu gewährleisten. Neben analogem FM (Frequenzmodulation) werden noch digitale Verfahren, wie zum Beispiel DMR und D-Star, als Sprachübertragungsverfahren genutzt.

Damit ein FM-Relais nicht durch Störungen eingeschaltet wird, reagiert es meist nur auf Signale mit einem bestimmten Ton. Dafür gibt es zwei Verfahren:
* *Subton (CTCSS)* [index:CTCSS]: Dein Funkgerät sendet während der ganzen Aussendung einen tiefen, kaum hörbaren Ton mit. Die Relais HB9UF auf dem Üetliberg und dem Pilatus verlangen $\qty{71,9}{\hertz}$. Fehlt der Subton oder ist er falsch eingestellt, bleibt das Relais stumm.
* *Tonruf* [index:Tonruf]: Du sendest zu Beginn kurz einen hörbaren Ton von $\qty{1750}{\hertz}$, meist über eine eigene Taste. Dieses Verfahren verwenden in der Schweiz nur noch wenige Relais.

Manche Relais, z. B. jene von HB9UF, senden den Subton auch selbst aus. Dann kannst du an deinem Funkgerät den *Tonsquelch* [index:Tonsquelch] einschalten (Anzeige z. B. *TSQ*): Der Lautsprecher öffnet nur, wenn der richtige Subton empfangen wird. Störungen und andere Stationen auf derselben Frequenz hörst du so nicht.

%<tip>
%Informationen zu Relais sowie den technischen Parametern und Besonderheiten erhält man vom nächstgelegenen DARC-Ortsverband, der relaisverantwortlichen Person oder aus dem Internet.
%</tip>
<tip>
Frequenzen, Töne, Betriebsarten und Kanalabstände der Schweizer Relais findest du in der [Relaisliste der USKA](https://uska.ch/de/funkamateure/repeater-liste-und-bandplaene/hb-voice-repeater-list/).
</tip>

[question:NE309]
[question:NE308]

Eine wichtige Einstellung ist die Kanalbandbreite bei FM-Betrieb. Wir erinnern uns: Die Bandbreite gibt an, wieviel "Platz" man im Frequenzspektrum mit der Aussendung belegt. Hier gibt es einerseits das Wide-FM für einen Kanalabstand von $\qty{25}{\kilo\hertz}$. Es wird am Display beispielsweise als *FM-W* angezeigt. Andererseits gibt es das Schmalband-FM (Narrow-FM), welches für einen Kanalabstand von nur $\qty{12,5}{\kilo\hertz}$ ausgelegt ist und z. B. am Funkgerät als *FM-N* dargestellt wird. In der Schweiz sind beide Kanalabstände verbreitet. Relais mit $\qty{12,5}{\kilo\hertz}$ mögen es gar nicht, wenn die Signale zu breit sind. Denn dadurch können verzerrte Signale entstehen und benachbarte Relaisfrequenzen gestört werden.

Umgekehrt solltest du bei einem Relais mit $\qty{25}{\kilo\hertz}$ Kanalabstand nicht Schmalband-FM einstellen. Der Hub deines Signals ist sonst zu gering, und du bist nur leise zu hören. Zudem kann dein Funkgerät die Aussendung des Relais verzerrt wiedergeben.

[question:BE407]
[question:BE417]

% ARK: Regel aus der deutschen Verordnung, in VNF, VVNF und Merkblatt des BAKOM nicht enthalten.
%Der Funkbetrieb über fernbediente Amateurfunkstellen ist grundsätzlich allen Funkamateuren mit zugeteiltem Rufzeichen zu gestatten. Zur Sicherstellung eines störungsfreien Betriebs kann der Betreiber allerdings andere Funkamateure von der Nutzung der Amateurfunkstelle ausschließen. 
%Die BNetzA ist hiervon zu unterrichten.

Bei Funkbetrieb über Relaisstationen sollten die Durchgänge möglichst kurz gehalten werden, damit mobile und portable Stationen das Relais leichter nutzen können, insbesondere, wenn sie sich nur kurzzeitig im Empfangsbereich befinden. Zwischen den Durchgängen sollte man eine Pause einhalten, um weiteren Stationen eine Möglichkeit zu geben, sich reinzumelden.

[question:BE406]
[question:BE404]

Bei einer gleichzeitigen Spracheingabe zweier unterschiedlicher Stationen wird die Aussendung des Relais bis zur Unlesbarkeit gestört. Um dieses sogenannte *Doppeln* zu vermeiden, sollte stets eine ordentliche Übergabe zwischen den Repeaternutzern erfolgen. Das bedeutet auch, erst dann mit der Aussendung zu beginnen, wenn die vorherige Station ihre Aussendung beendet hat.

---

% ------------------------------
%YPA: Auftrag an EVT: Indepth-Marginale zu Ordentliche Übergabe erklären

%EVT: Der Text dazu habe ich erstellt. Er ist jedoch zu lang für eine Marginale (2860 Zeichen inkl. Leerschläge).

%YPA: In diesem Fall in Kapitel 18 eine eigene Section machen dafür. Auf diese in 4.9 verweisen. Umsetzung erst im Januar. Hierzu ein Issue eröffnen.

%EVT: Issue #133 eröffnet: https://github.com/USKA-FOS/50ohm-contents-ch/issues/133
% ------------------------------

[question:NE310]
[question:BE405]


Eine Besonderheit gibt es bei der Beurteilung einer Funkverbindung über eine Relaisfunkstation. Da die Signalstärke, mit der man den Funkpartner empfängt, die Signalstärke der Relaisstation ist und nicht die Signalstärke des Funkpartners, verzichtet man auf deren Angabe. Im Rapport wird nur die Lesbarkeit (R) beurteilt.

---

<indepth>
**Korrekter Rapport bei Funkverbindungen übers Relais** <br/> Bei einer direkten Funkverbindung in Phonie gebe ich einen RS-Rapport (z.B. 59). Findet die gleiche Funkverbindung übers Relais statt, kann ich die Signalstärke meines Gesprächspartners nicht beurteilen, da ich ja nicht die ursprüngliche Aussendung meines Gesprächspartners empfange, sondern die Wiederausstrahlung durch das Relais. Deshalb kann nur eine Aussage über die Verständlichkeit des ankommenden Signals gemacht werden. Der Rapport beschränkt sich auf das R im RST-Rapport: "Dein Rapport: R = 5". Mit "R=5" kommt es auch ins Log und auf die QSL-Karte. Wer mag kann mündlich ergänzen (ohne Eintrag ins RST-Feld im Log und auf der QSL-Karte): "... und das Relais empfange ich mit S = 9".
</indepth>

[question:BE408]


%In der bereits besprochenen Anlage 1 der AFuV finden sich auch Vorgaben für die Sendeleistungen von Relaisstationen. Oberhalb von 30 MHz darf eine automatisch arbeitende Station mit maximal 50 W ERP betrieben werden.
%[question:VD503]
% Gibt es eine HB Rechtsgrundlage? 

% Den Titel von Relaisfunkstelle auf Relais geändert.
% Weitere Vorkommen von Relaisfunkstelle auf Relais geändert.
% TODO für Helvetisierung des Rufzeichenplans eingefügt. 
%YPA: Alles was nach Deutschland aussieht o.ä. deakiviert (%)
%ARK hat alles kontrolliert ob das was sichtbar ist passt. Details werden später noch ausgearbeitet (Stand 31.12.26, 17.10)
