--- style="font-size: smaller;"
* Konverter/Transverter mischen das Nutzsignal mit einer Oszillatorfrequenz; diese wird oft durch Frequenzvervielfachung erzeugt
* Liegt die Oszillatorfrequenz unterhalb des Nutzsignals, lässt sich die höhere Frequenz des Nutzsignals direkt zur höheren Ausgangsfrequenz des Konverters/Transverters mischen
* Liegt die Oszillatorfrequenz oberhalb des Nutzsignals, wird ein SSB-Signal invertiert (USB $\rightarrow$ LSB und LSB $\rightarrow$ USB)

---
[question:AF301]
---
[question:AF501]
--- style="font-size: smaller;"
#### Lösungsweg
* gegeben: $f_\mathrm{OSZ,o} = \qty{440}{\mega\hertz} - \qty{30}{\mega\hertz} = \qty{410}{\mega\hertz}$
* gegeben: $f_\mathrm{OSZ,u} = \qty{436}{\mega\hertz} - \qty{28}{\mega\hertz} = \qty{408}{\mega\hertz}$
* gegeben: $n = 9$
* gesucht: $f_\mathrm{Quarz,1}, f_\mathrm{Quarz,2}$

<fragment>
$f_\mathrm{Quarz,1} = \frac{f_\mathrm{OSZ,u}}{n} = \frac{\qty{408}{\mega\hertz}}{9} = \qty{45,333}{\mega\hertz}$
$f_\mathrm{Quarz,2} = \frac{f_\mathrm{OSZ,o}}{n} = \frac{\qty{410}{\mega\hertz}}{9} = \qty{45,556}{\mega\hertz}$
</fragment>
---
[question:AF502]
--- style="font-size: smaller;"
#### Lösungsweg
* gegeben: $f_\mathrm{OSZ,o} = \qty{434}{\mega\hertz} - \qty{30}{\mega\hertz} = \qty{404}{\mega\hertz}$
* gegeben: $f_\mathrm{OSZ,u} = \qty{430}{\mega\hertz} - \qty{28}{\mega\hertz} = \qty{402}{\mega\hertz}$
* gegeben: $n = 9$
* gesucht: $f_\mathrm{Quarz,1}, f_\mathrm{Quarz,2}$

<fragment>
$f_\mathrm{Quarz,1} = \frac{f_\mathrm{OSZ,u}}{n} = \frac{\qty{402}{\mega\hertz}}{9} = \qty{44,667}{\mega\hertz}$
$f_\mathrm{Quarz,2} = \frac{f_\mathrm{OSZ,o}}{n} = \frac{\qty{404}{\mega\hertz}}{9} = \qty{44,889}{\mega\hertz}$
</fragment>
