L'alimentation d'une antenne s'effectue toujours avec une tension et un courant, qui sont dans un certain rapport l'un par rapport à l'autre. Ce rapport est appelé impédance d'alimentation.

Pour qu'une puissance puisse être fournie, il faut toujours qu'une tension *et* un courant soient présents, car la puissance résulte de la multiplication de la tension et du courant. Si la tension ou le courant étaient nuls, il n'y aurait ni fourniture ni absorption de puissance.

Néanmoins, nous parlons d'antennes *alimentées en courant* pour certaines antennes et d'antennes *alimentées en tension* pour d'autres. Cela signifie que pour certaines antennes, un courant élevé est présent au point d'alimentation avec une tension relativement faible, ou une tension élevée avec un courant relativement faible.


---

Pour un dipôle demi-onde, l'impédance d'alimentation dépend de l'endroit où se fait l'injection. Cela est dû au fait que sur le dipôle, les porteurs de charge oscillent d'avant en arrière, et qu'au milieu, un nombre particulièrement important de porteurs de charge est déplacé, ce que nous appelons un ventre de courant, et aux extrémités, des tensions particulièrement élevées apparaissent, ce que nous appelons un ventre de tension. Là où aucune charge n'est déplacée, nous parlons d'un nœud de courant, et là où la tension est nulle, nous parlons d'un nœud de tension. La figure [ref:e_strom_spannung_speisung_dipol] montre la distribution du courant et de la tension sur le dipôle.

[question:EG203]

<margin>
[picture:787:e_strom_spannung_speisung_dipol:Dipôle demi-onde avec distribution de tension et de courant]
</margin>

---

Si nous alimentons un dipôle demi-onde au milieu, de nombreuses charges doivent être déplacées et nous parlons d'une antenne alimentée en courant (faible impédance d'alimentation). Un dipôle demi-onde alimenté à l'extrémité, en revanche, est une antenne alimentée en tension (haute impédance d'alimentation). Pour l'alimentation à l'extrémité, comme le montre la figure [ref:e_strom_spannung_speisung_dipol_ende], un dispositif d'adaptation est nécessaire. Nous en parlerons plus en détail uniquement dans la partie HB9.

<margin>
[picture:851:e_strom_spannung_speisung_dipol_ende:Dipôle demi-onde alimenté à l'extrémité]
</margin>

---

Les antennes alimentées en courant présentent donc une faible résistance et les antennes alimentées en tension une haute résistance.

Cela peut être bien illustré à l'aide de la loi d'Ohm :

$ R = \frac{U}{I} $

Si l'on alimente un dipôle au milieu, une tension relativement faible y est présente avec un courant élevé simultané. Le quotient de la tension et du courant est donc petit, la résistance résultante est par conséquent faible. Si l'alimentation se fait à l'extrémité du dipôle, une tension élevée y est présente, tandis que le courant tend vers zéro. Ainsi, le quotient devient très grand et la résistance résultante prend des valeurs élevées.

Pour les faibles résistances, nous parlons également de comportement *basse impédance* ($\downarrow\unit{\ohm}$) et pour les hautes résistances, de comportement *haute impédance* ($\uparrow\unit{\ohm}$).

<indepth>
Un ordre de grandeur courant pour l'*impédance d'alimentation* d'une antenne alimentée en courant est par exemple $\qty{36}{\ohm}$ à $\qty{100}{\ohm}$ et pour les antennes alimentées en tension $\qty{1500}{\ohm}$ à $\qty{4000}{\ohm}$.
</indepth>

---

<indepth>
La distribution du courant sur un dipôle dépend de la fréquence à laquelle l'antenne est utilisée. La figure [ref:e_stromverteilungen] montre la distribution du courant pour des multiples entiers de la fréquence fondamentale $f$ sur un dipôle alimenté au milieu. On peut voir que pour des multiples pairs de la fréquence fondamentale, un nœud de courant apparaît au point d'alimentation. Dans ce cas, le courant y est très faible, la tension en revanche élevée, et l'antenne apparaît à haute impédance au point d'alimentation. Pour cette raison, un dipôle alimenté au milieu n'est résonant que pour des multiples entiers impairs de la fréquence fondamentale. L'utilisation de plusieurs bandes peut être réalisée en déplaçant le point d'alimentation, par exemple vers l'un des ventres de courant comme dans la figure [ref:e_stromverteilungen]b (par exemple avec l'antenne Windom) ou vers l'extrémité de l'antenne (par exemple antenne EFHW ou Fuchs). Dans ces cas, des dispositifs d'adaptation sont nécessaires, que nous aborderons uniquement dans la partie HB9.
  
[picture:1050:e_stromverteilungen:Distributions de courant pour différentes fréquences fondamentales]
</indepth>

[question:EG204]
[question:EG205]
[question:EG206]
