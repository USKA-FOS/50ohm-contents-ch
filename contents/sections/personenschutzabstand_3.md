[index:NISV]

Bei der Emissionserklärung für eine Amateurfunkanlage können die erforderlichen Personenschutzabstände mit verschiedenen Verfahren ermittelt werden. Neben der im vorherigen Abschnitt beschriebenen Fernfeldberechnung sind auch Messungen und Simulationen zulässig. Die dafür üblichen Grenzwerte haben wir bereits in den Abschnitten [sec:personenschutzabstand_2] und [sec:personenschutzabstand_grenzwerte] kennengelernt. 

Da sich Messungen und Simulationen in einer schriftlichen Prüfung nur schwer sinnvoll abfragen lassen, beschränken sich die folgenden Prüfungsfragen auf Berechnungen mit der Näherungsformel. Bei allen Aufgaben ist die dafür erforderliche Bedingung $d > \frac{\lambda}{2\pi}$ erfüllt. Die Überprüfung dieser Bedingung wurde bereits in den Fragen zu den Abschnitten [sec:naeherungsformel_1] und [sec:naeherungsformel_2] behandelt. Versuche nun, die folgenden Aufgaben mithilfe der Näherungsformel aus dem vorherigen Abschnitt zu lösen.

<law>
Die gesetzlichen Vorgaben der Verordnung über den Schutz vor nichtionisierender Strahlung (**NISV**) werden im Abschnitt [sec:effektive_strahlungsleistung_erp_1] behandelt. 
</law>

<attention>
**Senderleistung, ERP und EIRP nicht verwechseln**

Senderleistung $P_\mathrm{S}$: die Leistung am Ausgang des Transceivers. Davon gehen alle Rechnungen aus.

Kabelverluste $a$: die Dämpfung zwischen Sender und Antenne in dB (BAKOM-Formelsammlung).

ERP:

$P_\mathrm{ERP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a}{\qty{10}{\dB}}}$

mit dem Gewinn in dBd, also bezogen auf den Halbwellendipol.

EIRP:

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_i - a}{\qty{10}{\dB}}}$

mit dem Gewinn in dBi, also bezogen auf den Kugelstrahler.

Daraus folgt

$P_\mathrm{EIRP} = P_\mathrm{ERP} \cdot 1,64$

(+2,15 dB)
</attention>

[question:AK106]
[question:AK108]
[question:AK109]
[question:AK110]
[question:AK111]
[question:AK112]

<indepth>
**Einfluss des Modulationsverfahrens**

Bei der Berechnung des Personenschutzabstands muss die für das jeweilige Modulationsverfahren massgebende Sendeleistung berücksichtigt werden. Die Spitzenleistung bei der Modulation (PEP) entspricht nicht bei jedem Modulationsverfahren der mittleren Sendeleistung.

Bei RTTY und FM kann für die Berechnung mit der vollen angegebenen Sendeleistung gerechnet werden. Bei anderen Betriebsarten kann eine Umrechnung erforderlich sein.

Für die Schweiz sind die geltenden Anforderungen der Verordnung über den Schutz vor nichtionisierender Strahlung (NISV) massgebend. Die Berechnung muss sicherstellen, dass die entsprechenden Immissionsgrenzwerte eingehalten werden.
</indepth>

[question:AK107]

Bei den drei nächsten Fragen ist die Vorgehensweise mehr oder weniger gleich. Für die Berechnung der elektrischen Feldstärke werden die Leistung am Speisepunkt der Antenne, der Gewinnfaktor und die Entfernung gebraucht.

[question:AK113]
[question:AK114]
[question:AK115]
