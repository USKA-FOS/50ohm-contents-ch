<left>
[picture:343:a_Brückenschaltung:Circuito a ponte tipico con 4 resistenze]

$\frac{R_1}{R_2} = \frac{R_3}{R_4}$
</left>
<right>
* Circuito di 4 resistenze per la misurazione della resistenza
* Due partitori di tensione collegati in parallelo
* Con rapporti di partizione di tensione uguali non scorre corrente attraverso il ponte
</right>
<note>
Ponte di misura di Wheatstone
</note>

---
[question:AD111]
---
[question:AD112]
---
[question:AD113]
--- style="font-size: 0.7em;"
#### Procedimento risolutivo
* dati: $R_1 = R_4 = \qty{1}{\kilo\ohm}$
* dati: $R_2 = R_3 = \qty{10}{\kilo\ohm}$
* dati: $U = \qty{11}{\volt}$
* incognita: $U_{AB}$

<fragment>
$\frac{U_A}{U} = \frac{R_2}{R_1 + R_2} \Rightarrow U_A = \frac{R_2}{R_1 + R_2} \cdot U = \frac{\qty{10}{\kilo\ohm}}{\qty{1}{\kilo\ohm} + \qty{10}{\kilo\ohm}} \cdot \qty{11}{\volt} = \qty{10}{\volt}$
</fragment>
<fragment>
$\frac{U_B}{U} = \frac{R_4}{R_3 + R_4} \Rightarrow U_B = \frac{R_4}{R_3 + R_4} \cdot U = \frac{\qty{1}{\kilo\ohm}}{\qty{10}{\kilo\ohm} + \qty{1}{\kilo\ohm}} \cdot \qty{11}{\volt} = \qty{1}{\volt}$
</fragment>
<fragment>
$U_{AB} = U_A - U_B = \qty{10}{\volt} - \qty{1}{\volt} = \qty{9}{\volt}$
</fragment>
