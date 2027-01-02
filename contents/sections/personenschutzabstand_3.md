[index:NISV]

Bei der Emissionserklärung für eine Amateurfunkanlage können die erforderlichen Personenschutzabstände mit verschiedenen Verfahren ermittelt werden. Neben der im vorherigen Abschnitt beschriebenen Fernfeldberechnung sind auch Messungen und Simulationen zulässig. Die dafür üblichen Grenzwerte haben wir bereits in den Abschnitten [sec:personenschutzabstand_2] und [sec:personenschutzabstand_grenzwerte] kennengelernt. 

Da sich Messungen und Simulationen in einer schriftlichen Prüfung nur schwer sinnvoll abfragen lassen, beschränken sich die folgenden Prüfungsfragen auf Berechnungen mit der Näherungsformel. Bei allen Aufgaben ist die dafür erforderliche Bedingung $d > \frac{\lambda}{2\pi}$ erfüllt. Die Überprüfung dieser Bedingung wurde bereits in den Fragen zu den Abschnitten [sec:naeherungsformel_1] und [sec:naeherungsformel_2] behandelt. Versuche nun, die folgenden Aufgaben mithilfe der Näherungsformel aus dem vorherigen Abschnitt zu lösen.

<law>
Die gesetzlichen Vorgaben der Verordnung über den Schutz vor nichtionisierender Strahlung (**NISV**) werden im Abschnitt [sec:effektive_strahlungsleistung_erp_1] behandelt. 
</law>

<attention>
**Senderleistung, ERP und EIRP nicht verwechseln**

Senderleistung $P_\mathrm{S}$: die Leistung am Ausgang des Senders. Wird eine Endstufe verwendet, zählt deren Ausgangsleistung.

Kabelverluste $a$: die Dämpfung zwischen Sender und Antenne in dB (BAKOM-Formelsammlung).

ERP:

$P_\mathrm{ERP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_\mathrm{d} - a}{\qty{10}{\dB}}}$

mit dem Gewinn in dBd, also bezogen auf den Halbwellendipol.

EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_\mathrm{d} - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_\mathrm{i} - a}{\qty{10}{\dB}}}$

mit dem Gewinn in dBi, also bezogen auf den Kugelstrahler.

Daraus folgt

$P_\mathrm{EIRP} = P_\mathrm{ERP} \cdot 1,64$

(+2,15 dB)
</attention>

<indepth>
**Einfluss des Modulationsverfahrens**

Für die Frequenzen in den folgenden Aufgaben ist die über 6 Minuten gemittelte Leistung massgebend (siehe Abschnitt [sec:personenschutzabstand_grenzwerte]). Bei RTTY und FM ist die Leistung während des Sendens konstant, deshalb rechnen wir in den folgenden Aufgaben mit der vollen Sendeleistung. Bei SSB und CW ist die mittlere Leistung kleiner als die Spitzenleistung (PEP).
</indepth>

[question:AK106]
[question:AK108]
[question:AK109]
[question:AK110]
[question:AK111]
[question:AK112]

[question:AK107]

Bei den nächsten drei Fragen ist die elektrische Feldstärke gesucht. Bestimme zuerst die Strahlungsleistung EIRP und setze sie mit der Entfernung in die Näherungsformel ein. Bei AK113 und AK114 berechnest du die EIRP aus Sendeleistung und Antennengewinn, bei AK115 aus der gegebenen ERP.

[question:AK113]
[question:AK114]
[question:AK115]
