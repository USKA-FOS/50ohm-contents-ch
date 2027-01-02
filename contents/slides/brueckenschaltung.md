<left>
[picture:343:a_Brückenschaltung:Circuit en pont typique avec 4 résistances]
  
$\frac{R_1}{R_2} = \frac{R_3}{R_4}$
</left>
<right>
* Circuit composé de 4 résistances pour mesurer une résistance
* Deux diviseurs de tension connectés en parallèle
* Lorsque les rapports des diviseurs de tension sont égaux, aucun courant ne circule dans le pont
</right>
<note>
Pont de mesure de Wheatstone
</note>

---
[question:AD111]
---
[question:AD112]
---
[question:AD113]
--- style="font-size: 0.7em;"
#### Méthode de résolution
* donné : $R_1 = R_4 = \qty{1}{\kilo\ohm}$
* donné : $R_2 = R_3 = \qty{10}{\kilo\ohm}$
* donné : $U = \qty{11}{\volt}$
* recherché : $U_{AB}$

<fragment>
$\frac{U_A}{U} = \frac{R_2}{R_1 + R_2} \Rightarrow U_A = \frac{R_2}{R_1 + R_2} \cdot U = \frac{\qty{10}{\kilo\ohm}}{\qty{1}{\kilo\ohm} + \qty{10}{\kilo\ohm}} \cdot \qty{11}{\volt} = \qty{10}{\volt}$
</fragment>
<fragment>
$\frac{U_B}{U} = \frac{R_4}{R_3 + R_4} \Rightarrow U_B = \frac{R_4}{R_3 + R_4} \cdot U = \frac{\qty{1}{\kilo\ohm}}{\qty{10}{\kilo\ohm} + \qty{1}{\kilo\ohm}} \cdot \qty{11}{\volt} = \qty{1}{\volt}$
</fragment>
<fragment>
$U_{AB} = U_A - U_B = \qty{10}{\volt} - \qty{1}{\volt} = \qty{9}{\volt}$
</fragment>
