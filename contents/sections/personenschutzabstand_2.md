Sendet eine ortsfeste Amateurfunkanlage mit einer effektiven Strahlungsleistung von mehr als $\qty{6}{\watt}$ ERP, muss der Funkamateur rechnerisch nachweisen, dass die Immissionsgrenzwerte der NISV eingehalten werden (NIS-Immissionsberechnung bzw. *Emissionserklärung*). Massgebend sind $\qty{6}{\watt}$ ERP – nicht $\qty{6}{\watt}$ Sendeleistung!

% Entfernte deutsche Regelung: Anzeige bei der BNetzA nach § 9 BEMFV ab 10 W EIRP ("Selbsterklärung")

Selbst ohne genaue Rechnung wird schnell deutlich, dass die Kombination aus $\qty{6}{\watt}$ Sendeleistung und einem Antennengewinn von $\qty{13}{\dBd}$ (Faktor $\num{20}$) in der folgenden Frage den Grenzwert von $\qty{6}{\watt}$ ERP deutlich überschreitet.

<indepth>
Zur Übung kann man das trotzdem rechnen: Wir nutzen erneut die Formel aus der Formelsammlung: 

$P_\mathrm{ERP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a}{\qty{10}{\dB}}} = \qty{6}{\watt} \cdot 10^{\frac{\qty{13}{\dBd}}{\qty{10}{\dB}}} \approx \qty{120}{\watt}$

Auch diese Rechnung lässt sich wieder leicht im Kopf durchführen, indem man den Gewinn in einzelne sinnvolle Anteile zerlegt:
  
$\qty{13}{\dBd} = \qty{10}{\dB} + \qty{3}{\dB}$

So ergibt sich:

$P_\mathrm{ERP} = \qty{6}{\watt} \cdot 10 \cdot 2 = \qty{120}{\watt}$
</indepth>

[question:EK104]

<law>
Den vollständigen Gesetzestext findet man in der [Verordnung
über den Schutz vor nichtionisierender Strahlung, Art. 13](https://www.fedlex.admin.ch/eli/cc/2000/38/de#art_13) 
</law>
  
In der [Wegleitung zur Emissionserklärung für Amateurfunkanlagen](https://uska.ch/de/download/wegleitung-d-08-03-02-rev-a-1/) der USKA ist beschrieben, wie der Sicherheitsabstand ermittelt wird. Die Immissionsgrenzwerte müssen überall eingehalten sein, wo sich Menschen aufhalten können (NISV Art. 13).

<margin>
Die *USKA* unterstützt ihre Mitglieder bei der Emissionserklärung für die eigene Amateurfunkstation.

[Jetzt Mitglied der USKA werden!](https://uska.ch/de/uska-beitreten/)
</margin>

% Entfernte deutsche Quelle: [Anleitung zur Durchführung der Anzeige ortsfester Amateurfunkanlagen nach §9 der BEMFV](https://50ohm.de/abemfv)

Wichtig ist dabei: Der Sicherheitsabstand bezieht sich nicht auf einen einzelnen Punkt der Antenne, sondern auf die gesamte Antennenstruktur. Mit anderen Worten, für jeden Punkt der Antenne muss sichergestellt sein, dass außerhalb des berechneten Sicherheitsabstands die Grenzwerte eingehalten werden.

[question:EK107]
