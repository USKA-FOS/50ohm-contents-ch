Un montage de deux résistances *en série* est souvent utilisé comme *diviseur de tension*. Nous examinons d’abord le *diviseur de tension non chargé*, tel qu’il apparaît également dans les exercices suivants. Dans un diviseur de tension non chargé, les tensions sont proportionnelles aux résistances. Cela signifie par exemple qu’une tension plus importante chute aux bornes d’une résistance de valeur élevée, tandis qu’une tension correspondamment plus faible est mesurable aux bornes d’une résistance de faible valeur.

<margin>
[picture:819:E 63. Spannungsteiler:Spannungsteiler]
</margin>

<indepth>
On trouve un diviseur de tension important par exemple à la *base* d’un transistor dans un circuit d’*amplificateur*. On parle donc de diviseur de tension de base. Nous l’examinerons plus en détail dans le chapitre sur les amplificateurs.
</indepth>

Cette relation peut être exprimée par différentes formules, que l’on trouve dans le *recueil de formules* :

$\frac{U_{1}}{U_{2}} = \frac{R_{1}}{R_{2}}$

ou

$\frac{U_{2}}{U_g} = \frac{R_{2}}{R_{1} + R_{2}}$

<danger>
Ces formules ne s’appliquent pas à un diviseur de tension chargé. Des questions à ce sujet suivront dans le chapitre [sec:spannungsteiler_2].
</danger>

Dans les questions suivantes, le terme diviseur de tension n’est pas mentionné directement, mais par la formulation : « Comment la tension se répartit-elle entre deux résistances montées en série… », on devrait reconnaître qu’il s’agit d’un diviseur de tension.

[question:ED101]

Aucune valeur de résistance concrète n’est indiquée, le résultat doit donc être présenté sous forme de formule générale. Selon l’énoncé, $R_1$ est 5 fois plus grand que $R_2$, donc la tension mesurée à ses bornes doit également être 5 fois plus grande, soit $R_1 = 5 \cdot R_2$.

Cette relation peut être exprimée par une formule.

$\frac{U_{1}}{U_{2}} = \frac{5 \cdot R_2}{R_2}$

Les $R_2$ se simplifient et on obtient :

$\frac{U_{1}}{U_{2}} = \frac{5}{1}$

Après un léger remaniement, nous obtenons le résultat :

$U_{1} = U_{2} \cdot \frac{5}{1}$

$U_{1} = 5 \cdot U_{2}$

[question:ED102]

Dans cette question, la relation est inverse de celle de la question ED 101. Selon l’énoncé, $R_1$ est 6 fois plus petit que $R_2$, donc la tension mesurée à ses bornes doit également être 6 fois plus petite.

Cette relation exprimée par une formule devient alors :

$\frac{U_{1}}{U_{2}} = \frac{1}{6}$
  
$U_{1} = U_{2} \cdot {\frac{1}{6}}$
  
$U_1 = \frac{U_2}{6}$

[question:ED103]

Dans cette question, des valeurs de résistance concrètes sont données pour déterminer le *rapport* du diviseur de tension. $R_1$ est à $R_2$ comme $\qty{10}{\kilo\ohm}$ est à $\qty{20}{\kilo\ohm}$, soit $1$ à $2$. $U_2$ doit donc être *double* de $U_1$. Mais c’est la *tension totale* $U_g$ qui est indiquée. Celle-ci est appliquée à une *résistance totale* de $\qty{30}{\kilo\ohm}$ et se répartit donc dans le *rapport* $30$ à $20$ (ou $3$ à $2$) par rapport à $R_2$. Aux bornes de $R_2$, on doit donc pouvoir mesurer une tension égale à $2/3$ de $U_g$.

Bien sûr, ce résultat peut également être calculé avec la formule du recueil de formules :

$\frac{U_{2}}{U_g} = \frac{R_{2}}{R_{1} + R_{2}}$

puis réarrangée pour $U_2$ :

$U_{2} = \frac{R_{2}}{R_{1} + R_{2}} \cdot U_g$
