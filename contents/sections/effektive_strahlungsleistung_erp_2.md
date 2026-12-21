[index:Strahlungsleistung]

Im Abschnitt [sec:effektive_strahlungsleistung_erp_1] haben wir bereits die *effektive Strahlungsleistung* (ERP) kennengelernt. Im Gegensatz zur EIRP bezieht sie sich nicht auf einen isotropen Strahler, sondern auf einen Halbwellendipol. Für die Berechnung ist nur die Leistung maßgeblich, die tatsächlich am Speisepunkt der Antenne ankommt. Verluste in der Speiseleitung, beispielsweise durch Kabeldämpfung, müssen daher von der Senderausgangsleistung abgezogen werden.

Die effektive Strahlungsleistung ergibt sich aus der an der Antenne zugeführten Leistung und dem Antennengewinn in der betrachteten Richtung:

$P_\mathrm{ERP}=P_\mathrm{Ant}\cdot G_\mathrm{d}$

Dabei ist $G_\mathrm{d}$ der auf einen Halbwellendipol bezogene Antennengewinn als linearer Faktor.

[question:AG501]

<indepth>
Effektive oder äquivalente Strahlungsleistung?

Die Abkürzung ERP steht für Effective Radiated Power (effektive Strahlungsleistung). In der Fachliteratur findet sich aber auch die Bezeichnung Equivalent Radiated Power (äquivalente Strahlungsleistung).

Interessanterweise verwendet selbst die Internationale Fernmeldeunion (ITU) beide Bezeichnungen: Während in den Radio Regulations (RR, Ziffer 1.162) von Effective Radiated Power die Rede ist, wird in verschiedenen ITU-Empfehlungen (z. B. ITU-T K.70 und K.91) die Bezeichnung Equivalent Radiated Power verwendet.

Auch nationale Fernmeldebehörden, beispielsweise in Deutschland, Kanada und Australien, verwenden die Bezeichnung Equivalent Radiated Power.

Beide Begriffe bezeichnen dieselbe physikalische Grösse, nämlich die auf einen Halbwellendipol bezogene Strahlungsleistung. Sie sind somit synonym zu verstehen.

Der Einheitlichkeit halber verwenden wir in den Lehrtexten von 50ohm durchgehend die Bezeichnung

- «effektive Strahlungsleistung» für ERP und

- «äquivalente isotrope Strahlungsleistung» für EIRP.
  
</indepth>

Die Leistung am Speisepunkt der Antenne lässt sich aus der Senderausgangsleistung und der Dämpfung der Speiseleitung bestimmen. Dazu wird die Dämpfung in einen linearen Dämpfungsfaktor $D$ umgerechnet. Bei einer Dämpfung von beispielsweise $\qty{10}{\dB}$ beträgt dieser Faktor $\num{0,1}$, sodass nur noch ein Zehntel der Senderleistung an der Antenne ankommt:

$P_\mathrm{Ant}=D\cdot P_\mathrm{Sender}$

Erst diese tatsächlich zugeführte Leistung wird anschließend mit dem Antennengewinn multipliziert, um die ERP zu berechnen.

[question:AK104]

Bei der nächsten Frage ist unbedingt auf die Rechenzeichen zu achten. Die Verluste werden von der Sendeleistung subtrahiert und danach mit dem Gewinnfaktor ($G_\mathrm{Antenne}$) multipliziert.
Da die ERP berechnet werden soll, muss der Bezug auf einen Halbwellendipol erfolgen.

[question:AG502]

Einen Hinweis auf die richtige Lösung der nächsten Frage gibt schon die [BAKOM Hilfstabelle Frequenzbänder](https://www.bakom.admin.ch/dam/de/sd-web/NMOiPhk4y4w5/hilfstabellen_frequenzbaender.pdf) und der Abschnitt [sec:antennengewinn]. Dort ist als maximale Leistung für das $\qty{630}{\meter}$-Band $\qty{5}{\watt}$ EIRP vorgegeben. Ein Halbwellendipol für diese Frequenz hätte eine Länge von etwa $\qty{315}{\meter}$ und ist daher für die meisten Funkamateure kaum realisierbar. In der Praxis kommen deshalb meist stark verkürzte Antennen zum Einsatz, deren Wirkungsgrad deutlich geringer ist als der eines unverkürzten Halbwellendipols. Ein Antennengewinn von $\qty{-20}{\dBd}$ ist daher durchaus plausibel. Da das verwendete Koaxialkabel nur eine geringe Länge hat, kann dessen Dämpfung in diesem Frequenzbereich vernachlässigt werden. Versuche nun, die folgende Frage zu lösen.

[question:AG503]
