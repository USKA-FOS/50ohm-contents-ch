Dans la section [sec:naeherungsformel_1], nous avons déjà vu une formule approchée permettant de calculer la distance de sécurité par rapport à une antenne :

$d = \frac{\sqrt{\qty{30}{\ohm}\cdot P_{\textrm{EIRP}}}}{E}$

Cette formule peut être appliquée à de nombreuses formes d’antennes, à condition que la condition

$d > \frac{\lambda}{2\pi}$

soit remplie, c’est-à-dire que nous nous trouvions en dehors du champ proche réactif. Nous allons maintenant examiner d’où viennent cette restriction et la valeur de $\qty{30}{\ohm}$ qui apparaît dans la formule.

Sous sa forme générale, la formule approchée s’écrit :

$d = \frac{\sqrt{\dfrac{Z_0}{4\pi}\cdot P_{\textrm{EIRP}}}}{E}$

Ici, $Z_0$ désigne l’impédance d’onde de l’espace libre. Comme nous l’avons vu dans la section [sec:nahfeld], celle-ci se rapproche, avec l’augmentation de la distance à l’antenne, de la valeur du champ lointain

$Z_0 \approx \qty{120\pi}{\ohm} \approx \qty{377}{\ohm}$

(cf. figure [ref:a_feldwellenwiderstand]). En substituant cette valeur dans l’expression $\frac{Z_0}{4\pi}$, on obtient :

$\frac{Z_0}{4\pi} \approx \frac{\qty{120\pi}{\ohm}}{4\pi} = \qty{30}{\ohm}$

On retrouve ainsi la formule approchée connue de la section [sec:naeherungsformel_1]. On comprend aussi pourquoi elle ne peut pas être utilisée dans le champ proche réactif : là, l’impédance d’onde n’est pas constante, mais dépend fortement de la distance, de la forme de l’antenne et de la direction considérée. Pour les calculs dans le champ proche réactif, c’est-à-dire pour des distances $d \le \frac{\lambda}{2\pi}$, il faut donc généralement recourir à des calculs plus détaillés, des simulations numériques ou des mesures.

<margin>
[picture:1116:a_feldwellenwiderstand:Évolution de l’impédance d’onde à travers les zones de champ proche et champ lointain (échelle logarithmique).]
</margin>

Si la formule approchée du champ lointain est appliquée à une antenne dipôle dès le champ proche rayonnant, on obtient généralement une distance de sécurité plus grande que nécessaire. L’impédance d’onde y est inférieure à $\qty{377}{\ohm}$, alors que la formule approchée utilise la valeur plus élevée du champ lointain. Le résultat est donc conservateur et se situe du côté de la sécurité.

Cela ne vaut cependant pas pour les antennes magnétiques et les antennes électriquement très courtes. La figure [ref:a_feldwellenwiderstand] montre par exemple que l’impédance d’onde d’une antenne magnétique en boucle dans le champ proche rayonnant peut nettement dépasser $\qty{377}{\ohm}$. La formule approchée du champ lointain donnerait dans ce cas une distance de sécurité trop faible. C’est pourquoi, pour de telles antennes, il faut utiliser d’autres méthodes, par exemple des programmes spéciaux de calcul en champ proche (simulations) ou des mesures.

[question:AK103]

Pour le calcul des distances de protection des personnes en dehors du champ proche réactif – sauf pour les antennes magnétiques et électriquement très courtes – on peut utiliser la formule approchée connue. Cela permet souvent d’éviter des mesures ou simulations fastidieuses. En particulier en fonctionnement portable, elle permet une estimation rapide et approximative de la distance de sécurité requise.
