Die eigenen Geräte zu reparieren ist für viele Funkamateure Ehrensache. Dabei darf man aber vor lauter Tatendrang die eigene Sicherheit nicht vergessen und den vorhandenen Schaden nicht vergrößern. 

Jede Reparatur beginnt mit der Fehlersuche. Selbstverständlich wird das Gerät zuerst vom Netz getrennt. Danach kann es geöffnet werden. Vor einem elektrischen Schlag ist man aber noch nicht sicher. Die Kondensatoren im Netzteil sind auch ohne Netzstromversorgung weiterhin geladen. 

Gerade bei den heute üblichen Schaltnetzteilen für Transistorendstufen ist die Spannung, die an einigen Kondensatoranschlüssen anliegt, höher als die Nennspannung des Netzes. Bei Röhrenendstufen ist die Spannung noch einmal deutlich höher! Das ist lebensgefährlich! 

Ohne weitere Eingriffe würde sich die Ladung erst nach und nach abbauen. Zur Sicherheit können wir die Kondensatoren entladen. Sie einfach kurzzuschließen ist keine gute Idee. Bei dieser Vorgehensweise ist ein tödlicher Stromschlag durchaus möglich. Im harmloseren Fall können die hohen Kurzschlussströme die Kondensatoren und andere Bauteile zerstören und einen Brand auslösen. 

Mit einem hochohmigen, isolierten Widerstand erfolgt die Entladung langsam und sicher. Der Widerstand muss für die Spannung am Kondensator geeignet und genügend belastbar sein. Maßgebend ist die Leistung zu Beginn der Entladung: $P = \frac{U^2}{R}$. Bei $\qty{400}{\volt}$ und $\qty{100}{\kilo\ohm}$ sind das $\qty{1,6}{\watt}$.

Wie lange die Entladung dauert, hängt von der Kapazität und vom Widerstand ab. Bei $\qty{470}{\micro\farad}$ und $\qty{100}{\kilo\ohm}$ beträgt die Zeitkonstante $\qty{47}{\second}$. Nach fünf Zeitkonstanten, also nach rund 4 Minuten, ist der Kondensator praktisch entladen. *Danach misst man nach, ob wirklich keine Spannung mehr anliegt!*

[question:AK201]

<tip>
Um wirklich auf der sicheren Seite zu sein, können Isolierhandschuhe in einer ausreichenden Schutzklasse getragen werden. Selbstverständlich ist nur isoliertes Werkzeug zu benutzen.
</tip>