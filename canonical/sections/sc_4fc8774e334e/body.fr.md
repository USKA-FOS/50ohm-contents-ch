Nous sommes souvent confrontés au problème qu'une valeur de résistance souhaitée n'est pas incluse dans la série dite « normalisée de résistances ». Il pourrait aussi arriver qu'une résistance doive dissiper une grande puissance, ce qui n'est pas possible avec des résistances individuelles du commerce – pour ne citer que deux exemples. Nous allons maintenant examiner comment obtenir d'autres valeurs de résistance en connectant des résistances en série ou en montage en parallèle.

À partir de la loi d'Ohm, nous pouvons déduire les règles des circuits de résistances en série et en montage en parallèle :

$U=R \cdot I$

<margin>
[picture:819:e_spannungsteiler:Diviseur de tension]
</margin>

La figure [ref:e_spannungsteiler] montre deux résistances $R_1$ et $R_2$, connectées l'une après l'autre. Elles sont traversées par le même courant *I*. Aux bornes des résistances, les tensions

$U_1 = R_1 \cdot I$ et $U_2 = R_2 \cdot I$ apparaissent.
La tension totale $U_g$ est simplement la somme de ces deux tensions :

$U_g = U_1 + U_2 = R_{\mathrm{ges}} \cdot {I} = R_1 \cdot I + R_2 \cdot I$

Nous pouvons maintenant calculer la résistance visible entre les bornes extérieures :
$R_{\mathrm{ges}} = \frac{U_g}{I} = R_1 + R_2$, car le courant $I$ se simplifie des deux côtés de l'équation.

Cela fonctionne également avec plus de deux résistances, comme indiqué dans le recueil de formules :

$R_{\mathrm{ges}} = R_1 + R_2 + R_3 + R_4 + \dots$

---

Mais que se passe-t-il si nous connectons deux résistances $R_1$ et $R_2$ en montage en parallèle comme le montre la figure [ref:e_parallelschaltung] ?

Maintenant, la même tension $U$ est appliquée aux deux résistances, ce qui fait circuler dans les résistances les courants

$I_1 = \frac{U}{R_1}$ et $I_2 = \frac{U}{R_2}$.

<margin>
[picture:945:e_parallelschaltung:Dans ce circuit, toutes les tensions et courants sont visibles.]
</margin>

Le courant circulant dans le circuit extérieur est la somme de ces deux courants :

$I = I_1 + I_2 = \frac{U}{R_1} + \frac{U}{R_2}$

Nous cherchons à nouveau une résistance totale $R_{\mathrm{ges}}$, pour laquelle doit alors valoir : $I=\frac{U}{R_{\mathrm{ges}}}$ et par conséquent :

$\dfrac{1}{R_{\mathrm{ges}}} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$

---

L'inverse de la résistance totale est donc la somme des inverses des résistances individuelles. Une conséquence est que, dans un montage en parallèle d'une série de résistances identiques, on divise simplement la valeur de la résistance individuelle par le nombre de résistances.

Ici aussi, nous pouvons effectuer le calcul pour un nombre quelconque de résistances en parallèle (cf. recueil de formules) :

$\dfrac{1}{R_{\mathrm{ges}}} = \dfrac{1}{R_1} + \dfrac{1}{R_2} + \dfrac{1}{R_3} + \dfrac{1}{R_4} + \dots$

L'expression pour deux résistances en parallèle peut également être écrite, selon les règles du calcul fractionnaire, comme :

$R_{\mathrm{ges}} = \dfrac{R_1 \cdot R_2}{R_1 + R_2}$

<tip>
Dans un montage en série, la valeur de la résistance totale est toujours supérieure à la plus grande résistance individuelle. Dans un montage en parallèle, la résistance totale est toujours inférieure à la plus petite résistance individuelle.
</tip>

---

[question:ED104]
[question:ED105]
[question:ED106]

<tip>
Veiller absolument à ce que les résistances utilisées dans le calcul aient toujours les mêmes unités. Nous recommandons toujours de passer autant que possible à l'unité de base ($\unit{\ohm}$). Si nous connectons par exemple une résistance de $\qty{1}{\kilo\ohm}$ et une de $\qty{10}{\ohm}$ en série, nous calculons $\qty{1000}{\ohm} + \qty{10}{\ohm} = \qty{1010}{\ohm}$.
</tip>

---

Certains des exercices contiennent des réseaux de résistances, dans lesquels apparaissent à la fois un montage en série et un montage en parallèle. Dans ce cas, nous procédons de manière à convertir d'abord, par exemple, le montage en parallèle en une résistance équivalente, que nous combinons ensuite avec la troisième résistance connectée en série. Ou l'inverse, selon ce qui semble approprié d'après le schéma.

<tip>
[picture:305:e_tipp_aufgabe:Exemple de circuit]

Une méthode de résolution importante est la « méthode de l'observation attentive » ... il y a par exemple un circuit qui comporte une résistance $R_1$ en série avec deux résistances $R_2$ et $R_3$ connectées en parallèle. Les valeurs sont $R_1 = \qty{1}{\kilo\ohm}$, $R_2 = \qty{2000}{\ohm}$ et $R_3 = \qty{2}{\kilo\ohm}$. Or, $\qty{2}{\kilo\ohm} = \qty{2000}{\ohm}$. Le montage en parallèle de $R_2$ et $R_3$ donne une résistance deux fois plus petite : $\qty{1000}{\ohm} = \qty{1}{\kilo\ohm}$. Nous la connectons en série avec $R_1$ et obtenons le résultat : $R_{\mathrm{ges}} = \qty{2}{\kilo\ohm}$.
</tip>

[question:ED111]
[question:ED110]
[question:ED112]
[question:ED113]
[question:ED108]
[question:ED109]

Pour les considérations de puissance, il est préférable de partir de l'expression connue pour la puissance :

$P = U \cdot I$

Dans un montage en série de, par exemple, trois résistances identiques, le même courant traverse toutes les résistances, mais à chaque résistance individuelle, seulement un tiers de la tension extérieure apparaît. Dans un montage en parallèle, la même tension est appliquée à toutes les résistances, mais le courant se répartit sur trois chemins. Dans les deux cas, le circuit supporte donc trois fois la puissance de la résistance individuelle.

[question:ED107]
