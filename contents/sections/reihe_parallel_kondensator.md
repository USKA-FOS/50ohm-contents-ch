Les condensateurs sont utilisés dans de nombreuses applications en série, en parallèle ou en technique de circuit mixte. Le montage en parallèle est plus simple à comprendre, c'est pourquoi nous l'examinons d'abord.

Avec le montage en parallèle, davantage de plaques se font face, augmentant ainsi la surface des plaques proportionnellement. Par conséquent, la capacité dans le circuit total augmente également.

<margin>
[picture:822:e_3C-parallel: Montage en parallèle de 3 condensateurs]
</margin>

---

Avec un montage en parallèle de deux condensateurs de même taille, la capacité double, la tenue en tension reste la même. Bien sûr, on peut calculer la capacité totale. La formule se trouve dans le recueil de formules :

$C_{\mathrm{ges}} = C_{1} + C_{2} + C_{3} + \dots$

<tip>
La capacité totale est toujours plus grande que la plus grande capacité individuelle dans un montage en parallèle.
</tip>

Dans l'exercice suivant, une difficulté supplémentaire est présente car les préfixes des valeurs de capacité sont différents. Il faut d'abord convertir toutes les valeurs en un préfixe commun. Les nombres ne doivent pas être trop grands ni trop petits, il est donc recommandé de choisir le préfixe nano ($\unit{\nano}$).

$\begin{split} \qty{0,1}{\micro\farad} &= \qty{100}{\nano\farad} \\ \qty{50000}{\pico\farad} &= \qty{50}{\nano\farad}\end{split}$

Maintenant, il suffit d'additionner toutes les valeurs en $\unit{\nano\farad}$.

[question:ED117]

<margin>
[photo:262:a_Netzteil BEKO PA $7 \times \qty{10000}{\micro\farad}$ parallel: Montage en parallèle de $7 \times \qty{10000}{\micro\farad}$ dans une alimentation d'étage final]
</margin>

L'exercice suivant peut être utilisé comme test de compréhension.

[question:ED118]


---

Avec un montage en série de condensateurs, comme illustré dans la figure [ref:e_3C-parallel], la tenue en tension augmente, mais la capacité diminue. Bien sûr, on peut à nouveau calculer la capacité totale. Celle-ci est très similaire au montage en parallèle de résistances :

$\frac{1}{C_{\mathrm{ges}}} = \frac{1}{C_{1}} + \frac{1}{C_{2}} + \frac{1}{C_{3}}$

<margin>
[picture:823:e_3C-parallel: Montage en série de 3 condensateurs]
</margin>

<tip>
La capacité totale est toujours plus petite que la plus petite capacité individuelle dans un montage en série.
</tip>

<tip>
Pour résoudre les exercices, la démarche suivante est recommandée :
  
1. Esquissez le circuit.
2. Notez les valeurs de capacité à côté des composants.
3. Convertissez en préfixes identiques.
4. Simplifiez le circuit en regroupant les parties de circuit similaires.
5. Calculez la capacité totale étape par étape.
</tip>

Si tous les condensateurs ont des valeurs de capacité identiques, on peut facilement calculer la capacité totale en divisant une capacité individuelle par 3. Dans l'exercice suivant, on calcule $\qty{0,33}{\micro\farad} / 3 = \qty{0,11}{\micro\farad}$.

[question:ED119]

Dans le montage en série de condensateurs de l'exercice suivant, on trouve $\unit{\micro\farad}$ et $\unit{\nano\farad}$ comme préfixes. Il est très judicieux de convertir d'abord $\qty{200000}{\nano\farad}$ en $\qty{200}{\micro\farad}$. Pour un montage en série, on peut maintenant appliquer la formule du recueil de formules.


$C_{\mathrm{ges}} =\frac{1}{\frac{1}{\qty{100}{\micro\farad}} + \frac{1}{\qty{200}{\micro\farad}} + \frac{1}{\qty{200}{\micro\farad}}}$

[question:ED120]

---
  
Dans la question suivante, 3 condensateurs sont combinés en série et en parallèle.

[question:ED121]

Quelle partie du circuit peut être simplifiée en premier ? Correct : le montage en série.
Ce sous-groupe a comme capacité totale la moitié de $\qty{10}{\nano\farad}$, soit $\qty{5}{\nano\farad}$. Maintenant, il est plus facile de continuer, car dans un montage en parallèle, les valeurs de capacité s'additionnent. Félicitations pour le résultat de $\qty{10}{\nano\farad}$.

Les exercices suivants sont similaires et faciles à résoudre.

[question:ED122]
[question:ED123]
[question:ED124]

%<margin>
%
%Aides à la résolution :
%
%*ED 118:* Montage en série de $\qty{22}{\nano\farad}$, $\qty{0,033}{\micro\farad} = \qty{33}{\nano\farad}$ et $\qty{15000}{\pico\farad} = \qty{15}{\nano\farad}$.
%$\frac{1}{C_{\mathrm{ges}}} = \frac{1}{\qty{22}{\nano\farad}} + \frac{1}{\qty{33}{\nano\farad}} + \frac{1}{\qty{15}{\nano\farad}}$
%En réalité, il n'est pas nécessaire de calculer, car il n'y a qu'un résultat inférieur à $\qty{15}{\nano\farad}$.
%*ED 120:* $\qty{50}{\micro\farad}$
%*ED 122:* $C_2 = \qty{1}{\micro\farad}$ et $C_3 = \qty{1}{\micro\farad}$ en parallèle donnent ensemble $\qty{2}{\micro\farad}$. Avec $C_1 = \qty{2}{\micro\farad}$ en série, cela donne la moitié, soit $\qty{1}{\micro\farad}$.
%
%*ED 123:* $C_2 = \qty{4}{\nano\farad}$ et $C_3 = \qty{4}{\nano\farad}$ en parallèle donnent ensemble $\qty{8}{\nano\farad}$. Avec $C_1 = \qty{8}{\nano\farad}$ en série, cela donne la moitié, soit $\qty{4}{\nano\farad}$.
%
%*ED 124:* $C_2 = \qty{100}{\nano\farad}$ et $C_3 = \qty{100000}{\pico\farad} = \qty{100}{\nano\farad}$ en parallèle donnent ensemble $\qty{200}{\nano\farad}$. Avec $C_1 = \qty{200}{\nano\farad}$ en série, cela donne la moitié, soit $\qty{100}{\nano\farad}$.
%</margin>
