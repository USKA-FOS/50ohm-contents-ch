<margin>
[include:hamnet_map]

[photo:1003:hamnet_link_titlis:Standort Titlis Anlage der SWISS-ARTG, Dieter HB9CJD am Einrichten des HAMNET-Links nach HB9BA (Weissenstein), ein 85 cm Spiegel für 5 GHz]
</margin>

Im Kapitel [sec:linkstrecken] haben wir Grundlagen zu Linkstrecken und einschlägige BAKOM-Vorschriften kennengelernt. Hier geht es jetzt konkret um die Technik von HAMNET.

Eine besondere Rolle im Amateurfunk nimmt das HAMNET ein – ein Netzwerk, das ausschließlich Funkamateuren vorbehalten ist. HAMNET (Highspeed Amateurradio Multimedia Network) ist ein von Funkamateuren entwickeltes und betriebenes IP-basiertes Netzwerk. In seiner Funktionsweise ähnelt es dem Internet, nutzt jedoch überwiegend Funkstrecken zur Datenübertragung.

Ursprünglich wurde HAMNET als schrittweiser Ersatz für das seit den 1980er-Jahren bestehende Packet-Radio-Netz konzipiert und hat dieses inzwischen nahezu vollständig abgelöst. Die schnellen Datenverbindungen zwischen den einzelnen Einstiegspunkten und Knoten werden hauptsächlich über die Mikrowellenbänder 6 cm, 9 cm und 13 cm realisiert. Das Bild [ref:hamnet_link_titlis] zeigt, wie auf dem Titlis die Antenne für eine solche Verbindung eingerichtet wird. Für den Zugang zum HAMNET benötigt man freie Sicht zu einem HAMNET-Knoten mit Benutzerzugang sowie einen geeigneten WLAN-Transceiver mit Richtantenne.

---

<margin>
Die [*SWISS-ARTG*](https://www.swiss-artg.ch/index.php?id=9) bietet für ihre Mitglieder einen VPN-Zugang über die sogenannte [HAMCloud](https://www.swiss-artg.ch/index.php?id=37) an. Dies ermöglicht den Zugang zum HAMNET, auch wenn kein direkter Einstieg über Funk möglich ist.

[Jetzt Mitglied der SWISS-ARTG werden!](https://www.swiss-artg.ch/index.php?id=11)
</margin>

Nutzen kann man das HAMNET genauso wie das Internet, im einfachsten Fall mit einem Webbrowser. Das ist möglich, weil das sogenannte Internet-Protokoll (IP) und alles, was darauf aufbaut, auch für andere Zwecke als für das Internet verwendet werden kann.

[question:EE414]

Das HAMNET ist genau wie das Internet ein Verbund aus vielen einzelnen Netzwerken. Wenn sich zwei Teilnehmer nicht direkt erreichen können, dann werden die Datenpakete entsprechend über andere Knoten weitergeleitet.

[question:EE412]

In so großen Gebilden schafft man dadurch Ordnung, dass alle Computer nummeriert sind. Die Nummern der Teilnehmer heißen IP-Adressen. Es existieren die Versionen IPv4 und IPv6. Für unser Hobby genügt es meistens, sich mit der einfacheren Version 4 zu befassen.

---

IPv4-Adressen sind Binärzahlen mit einer Länge von 32 Bit. Geschrieben werden vier Dezimalzahlen, von denen jede für 8 Bit steht, mit Punkten dazwischen. Die größtmögliche Zahl ist 255 entsprechend der Binärzahl 11111111.

Bei allen Computern, die sich im selben Netzwerk befinden, ist der Anfang der IP-Adressen gleich. Dieser Netzanteil hat eine variable Länge. Große Netzwerke brauchen viele der 32 Bits, um hinten im sogenannten Hostanteil ihre Computer zu nummerieren. Sie verwenden dafür einen kürzeren Netzanteil. Bei kleinen Netzwerken ist es genau umgekehrt.

Die Länge des Netzanteils gibt man am einfachsten mit einem Schrägstrich hinter der IP-Adresse an. 141.17.5.18/24 bedeutet zum Beispiel, dass der Netzanteil 24 Bit lang ist. Bei allen Rechnern im gleichen Netzwerk beginnt die Adresse mit 141.17.5. Zum Durchnummerieren aller Stationen bleiben nur 8 der 32 Bits übrig. Es handelt sich also um ein relativ kleines Netzwerk.

<indepth>
*Classless Inter-Domain Routing (CIDR)*

Die Schreibweise mit dem Schrägstrich, zum Beispiel /24, gehört zum Verfahren CIDR. Früher gab es nur drei feste Netzgrössen, die Klassen A (/8), B (/16) und C (/24). Für 300 Computer war ein Netz der Klasse C zu klein und eines der Klasse B mit rund 65 000 Adressen viel zu gross.

Seit 1993 darf der Netzanteil beliebig lang sein. Jedes zusätzliche Bit halbiert die Zahl der Adressen: Ein /24-Netz hat 256, ein /25-Netz 128 und ein /26-Netz 64. Je zwei davon sind normalerweise reserviert.

Benachbarte Netze lassen sich zudem zusammenfassen: Aus 141.17.4.0/24 und 141.17.5.0/24 wird 141.17.4.0/23. Entfernte Router brauchen dafür nur noch einen Eintrag statt zwei.

Die alten Bezeichnungen hört man trotzdem noch, vor allem «Klasse C» für ein /24-Netz.
</indepth>

---

Die meisten Netzwerkgeräte verlangen eine andere Schreibweise, nämlich die Subnetzmaske (siehe Abbildung [ref:netzmaske]). Das sind 32 Bit in der gleichen Notation wie IP-Adressen. Bits, die für den Netzanteil stehen, werden mit einer 1 gekennzeichnet und Bits des Hostanteils mit einer 0. Die Netzmaske beginnt also mit so vielen Einsen, wie der Netzanteil lang ist. Der Rest wird mit Nullen aufgefüllt. Heimnetze und kleine Firmennetze verwenden fast immer die Netzmaske 255.255.255.0, die das Gleiche bedeutet wie /24.

Netzwerkgeräte können nur innerhalb ihres eigenen lokalen Netzwerks direkt miteinander kommunizieren. Das erkennen sie daran, dass sich aus ihrer eigenen IP-Adresse und Subnetzmaske derselbe Netzanteil ergibt wie beim Partner. In allen anderen Fällen schicken sie die Daten an einen Router. Das ist eine Zwischenstation, die zwei oder mehr Netzwerke miteinander verbindet. Wenn ein Gerät mit mehreren Netzwerken direkt verbunden ist, hat es in jedem eine eigene IP-Adresse. Abbildung [ref:netzwerk] zeigt ein Beispiel: Der linke Router verbindet das interne Netz mit dem Servernetz. Im internen Netz hat er die Adresse 10.33.0.1, im Servernetz die Adresse 141.17.5.18.

<margin>
[picture:699:netzmaske:IPv4-Adresse und Netzmaske in Dezimal- und Binärschreibweise]
</margin>

<margin>
[picture:706:netzwerk:Ausschnitt aus einer Netzwerk-Infrastruktur]
</margin>

Alle Teilnehmer eines Netzwerks sollen den Router quasi gleichzeitig nutzen können. Deshalb werden in IP-Netzen keine festen Leitungen geschaltet. Stattdessen teilen die Computer alle Datenströme in Pakete auf, also in kurze Abschnitte. Die Weiterleitung dieser einzelnen Pakete nennt man Paketvermittlung.

[question:EE413]
