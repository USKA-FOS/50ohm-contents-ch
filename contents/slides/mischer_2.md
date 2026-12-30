## Steuerkennlinien

<left>
[picture:804:mischer_linear_vs_nichtlinear:Linearer Widerstand und nichtlineare Diode]
Steuerkennlinien können linear oder nichtlinear sein
</left>
<right>
* Im linearen Bereich finden keine Verzerrungen statt
* Mathematisches Verhalten wie bei Addition
</right>

---
### Nichtlinearer Bereich

* Im nichtlinearen Bereich wird das Eingangssignal durch die Steuerkennlinie verzerrt
* Mathematisches Verhalten wie bei einer Multiplikation
* Deshalb findet im nichtlinearen Bereich immer ein Mischprozess statt
* Mischprodukte erzeugen immer zusätzliche Frequenzen im Ausgangssignal

---
[question:AF212]
--- style="font-size: smaller;"
## Ringmischer

<left>
[picture:805:mischer_ringmischer:Balancemischer, Ringmischer oder auch Ringmodulator]
</left>
<right>
* Am Ausgang eines Mischers soll nur das Mischprodukt erscheinen
* Unerwünschte Mischprodukte und die Eingangssignale sollen maximal unterdrückt werden
* 4 Dioden in Ringschaltung
* Oszillator an $U_2$ schaltet immer zwei Dioden leitend
* $U_1$ gelangt abwechselnd direkt und umgepolt zum Ausgang (Polwender)
</right>
<note>
Nicht mit der Brückenschaltung verwechseln! 
</note>

--- style="font-size: smaller;"
[include:applet_ringmodulator]

<note>
* Applet zeigt beide Schaltzustände des Ringmodulators getrennt
* Schwellenspannungen der Dioden vernachlässigt, Übertrager 1:1 angenommen
* Für $U_2$ rechteckförmige Spannung angenommen, es wird hart umgeschaltet
* Ein Ausgangsfilter muss die dadurch entstehenden hohen Frequenzen später filtern
</note>

---
[question:AF213]
---
[question:AF214]
