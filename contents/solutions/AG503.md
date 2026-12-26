# Lösung 1:

Ein Halbwellendipol für diese Frequenz hätte eine Länge von etwa $\qty{315}{\meter}$ und ist daher für die meisten Funkamateure kaum realisierbar. In der Praxis kommen deshalb meist stark verkürzte Antennen zum Einsatz, deren Wirkungsgrad deutlich geringer ist als der eines unverkürzten Halbwellendipols. Ein Antennengewinn von $\qty{-20}{\dBd}$ ist daher durchaus plausibel. Da das verwendete Koaxialkabel nur eine geringe Länge hat, kann dessen Dämpfung in diesem Frequenzbereich vernachlässigt werden.

Einen Hinweis zu dieser Frage gibt die [BAKOM Hilfstabelle Frequenzbänder](https://www.bakom.admin.ch/dam/de/sd-web/NMOiPhk4y4w5/hilfstabellen_frequenzbaender.pdf). Dort ist als maximale Leistung für das $\qty{630}{\meter}$-Band $\qty{5}{\watt}$ EIRP vorgegeben. Damit scheiden $\qty{5}{\watt}$ und $\qty{50}{\watt}$ ERP aus ($\qty{5}{\watt}$ ERP entsprechen etwa $\qty{8,2}{\watt}$ EIRP). Welche der beiden übrigen Antworten richtig ist, zeigt erst die Rechnung in Lösung 2. 

# Lösung 2:

Zur Lösung der Frage kann man auf die Tabelle mit den Leistungsverhältnissen in der Formelsammlung zurückgreifen. Dort ist für $\qty{-20}{\dB}$ der Faktor $\num{0,01}$ angegeben.

$\qty{50}{\watt}\cdot 0,01 = \qty{0,5}{\watt}$

EIRP bezieht sich auf einen isotropen Strahler. Gegenüber einem isotropen Strahler hat ein Dipol einen Gewinn von 2,15 dB (Faktor 1,64).

**Zusatzfrage: Berechne die EIRP und beurteile die Zulässigkeit!**

$P_\mathrm{EIRP}=0{,}5\cdot 1{,}64$

${P_\mathrm{EIRP}=0{,}82\mathrm{W}}$

Vergleich mit den gesetzlichen Limiten

| Land | Gesetzliches Limit | Berechneter Wert | Ergebnis |
| Deutschland | 1 W ERP | 0,5 W ERP | eingehalten |
| Schweiz | 5 W EIRP | 0,82 W EIRP | eingehalten |

%ARK: Vergleich der beiden Länder bewusst eingeführt, um EIRP zu beiden.
