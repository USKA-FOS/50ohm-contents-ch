Nous avons déjà abordé la notion de puissance comme produit du courant et de la tension ($P = U \cdot I$). Ici, nous approfondissons ce sujet, notamment en nous familiarisant avec la manipulation de formules.

---

Pour cela, nous considérons le circuit de la figure [ref:e_leistung_r]. Il montre comment la puissance électrique est convertie en chaleur dans une résistance. Supposons que les grandeurs $P$ et $R$ sont connues, on peut alors déterminer la tension $U$ à l'aide de la formule de la puissance ($P = U \cdot I$) et de la loi d'Ohm ($U = R \cdot I$).

<margin>
[picture:1013:e_leistung_r:La puissance est convertie en chaleur dans la résistance $R$]
</margin>
  
---

<tip>
Dans le [recueil de formules de l'OFCOM](https://www.bakom.admin.ch/de/amateurfunk-pruefungen#Zugelassene-Hilfsmittel-f%C3%BCr-die-Amateurfunkpr%C3%BCfungen), on ne trouve que les formules de base. La manipulation de formules simples fait partie de la matière d'examen et doit être maîtrisée. Du papier brouillon est disponible lors de l'examen.
</tip>
  
Nous commençons par réarranger l'équation de la loi d'Ohm pour isoler le courant :

$\begin{align*} U &= R \cdot I &\quad\quad\quad &|~: R\\ \frac{U}{R} &= \frac{\cancel{R} \cdot I}{\cancel{R}}\\[1.5ex] I &= \frac{U}{R} \end{align*}$

En substituant cette expression pour $I$ dans notre formule de puissance, nous obtenons :

$\begin{split} P &= U \cdot \frac{U}{R}\\P&=\frac{U^2}{R} \end{split}$

Nous résolvons cette équation pour $U^2$ en multipliant les deux côtés par R :

$\begin{align*} P &= \frac{U^2}{R} &\quad\quad\quad &|~\cdot R\\ U^2 &= P \cdot R\end{align*}$

Maintenant, nous souhaitons déterminer la tension $U$. Pour cela, nous appliquons l'opération inverse de la mise au carré, à savoir l'extraction de la racine carrée. Nous obtenons ainsi :

$\begin{align*} U^2 &= P \cdot R &\quad\quad\quad &|~\sqrt{~~}\\ U &= \sqrt{P \cdot R}\end{align*}$

Dans certaines questions d'examen, il est important de reconnaître les bonnes relations. À l'aide du recueil de formules, la solution correcte peut toujours être déduite.

[question:EB504]
  
Le lien entre le courant $I$, la résistance $R$ et la puissance $P$ peut également être déduit pour le courant $I$ en substituant la loi d'Ohm dans la formule de puissance.

Nous commençons avec les deux équations $P = U \cdot I$ et $U = R \cdot I$. En substituant la deuxième équation dans la première pour $U$, on obtient :

$\begin{split} P &= R \cdot I \cdot I\\ P &= I^2 \cdot R \end{split}$

Nous résolvons pour $I^2$ en divisant les deux côtés par R : 

$\begin{align*} P &= I^2 \cdot R &\quad\quad\quad &|~:~R\\ I^2 &= \frac{P}{R} \end{align*}$

Dans la dernière étape, nous extrayons la racine carrée :

$\begin{align*} I^2 &= \frac{P}{R} &\quad\quad\quad &|~\sqrt{~~}\\ I &= \sqrt{\frac{P}{R}}\end{align*}$

[question:EB505]

Si l'on connaît la puissance $P$ et le courant $I$ ou la tension $U$, on peut toujours en déduire la résistance $R$.

Nous connaissons déjà :

$P=\frac{U^2}{R}$

Nous résolvons pour R en multipliant les deux côtés de l'équation par R puis en divisant par P :

$R = \frac{U^2}{P}$

D'autre part, $P = I^2 \cdot R$. Nous divisons les deux côtés par $I^2$ et obtenons l'expression recherchée :

$R = \frac{P}{I^2}$

[question:EB506]

Toutes les relations présentées précédemment en technique des tensions continues entre puissance, courant et tension sont également valables pour le courant alternatif. Cependant, il faut utiliser les valeurs efficaces du courant et de la tension. Le chapitre [sec:spitze_effektiv_wert] explique comment calculer la valeur efficace à partir de la valeur de crête : 

$U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}\quad \text{ resp. }\quad \hat{U} = U_\text{eff} \cdot \sqrt{2}$

[question:EB503]

Cela signifie que nous pouvons maintenant résoudre, avec toutes les formules dérivées précédemment, les tâches suivantes issues du monde de la haute fréquence – c'est-à-dire de la tension alternative.

%%%%%

[question:EB507]

La valeur efficace est ici $U_\text{eff} = \qty{100}{\volt}$. La résistance de terminaison est de $\qty{50}{\ohm}$ (une résistance active pure). On cherche la puissance sur la charge.

$P = \frac{U^2}{R} =\frac{(\qty{100}{\volt})^2}{\qty{50}{\ohm}} = \qty{200}{\watt}$

%%%%%

[question:EB508]

Même si le courant est connu, on peut calculer avec la formule connue $P = I^2 \cdot R$. Nous substituons :
  
$P = (\qty{2}{\ampere})^2 \cdot \qty{50}{\ohm} = \qty{200}{\watt}$

%%%%%

[question:EB509]

Pour calculer la puissance dissipée dans une résistance de $\qty{100}{\ohm}$ à laquelle une tension de $\qty{10}{\volt}$ est appliquée, nous utilisons à nouveau :

$P = \frac{U^2}{R} = \frac{(\qty{10}{\volt})^2}{\qty{100}{\ohm}} = \qty{1}{\watt} $

%%%%%

[question:EB510]

Répondre à cette question nécessite un peu de réflexion. Une tenue en tension maximale ($\qty{700}{\volt$) et une puissance maximale ($\qty{1}{\watt}$) sont indiquées. La question est de savoir quelle limite est atteinte en premier lorsque nous augmentons la tension.

Calculons d'abord la tension qui doit être appliquée à la résistance ($\qty{10}{\kilo\ohm}$) pour atteindre exactement la puissance admissible. Pour cela, nous calculons (dérivation ci-dessus) :

$U = \sqrt{P \cdot R} = \sqrt{\qty{1}{\watt} \cdot \qty{10000}{\ohm}} = \qty{100}{\volt}$

C'est déjà la tension continue maximale recherchée !

%%%%%

[question:EB511]

Le calcul est le même que dans la tâche précédente, seules les valeurs numériques sont différentes :

$U = \sqrt{P \cdot R} = \sqrt{\qty{6}{\watt} \cdot \qty{10^5}{\ohm}} \approx \qty{774,6}{\volt} \approx \qty{775}{\volt}$

%%%%%

[question:EB512]

Si la valeur de la résistance et la capacité de charge maximale sont données et que l'on demande le courant maximal, nous utilisons la relation :

$I = \sqrt{\frac{P}{R}} =  \sqrt{\frac{\qty{23}{\watt}}{\qty{120}{\ohm}}} \approx \qty{0,4378}{\ampere} \approx \qty{438}{\milli\ampere}$

[question:EB513]

Dans cette question, un oscilloscope est utilisé pour mesurer la tension crête à crête sur la charge. Cette tension est $U_\text{SS} = \qty{25}{\volt}$. Cela signifie que la valeur de crête est $\hat{U} = \qty{12,5}{\volt}$. Nous calculons d'abord la valeur efficace de la tension :

$U_\text{eff} = \frac{\hat{U}}{\sqrt{2}} = \frac{\qty{12,5}{\volt}}{\sqrt{2}} \approx \qty{8,84}{\volt}$

Ensuite, le courant efficace (loi d'Ohm) :

$I_\text{eff} = \frac{U_\text{eff}}{R} = \frac{\qty{8,84}{\volt}}{\qty{1000}{\ohm}} \approx \qty{8,8}{\milli\ampere}$

Avec cela, on pourrait aussi calculer la puissance efficace, mais la question ne va pas aussi loin.

---

[question:EB514]

La réponse à cette question peut enfin être calculée très bien de tête. Ici, 11 résistances identiques, comme le montre la figure [ref:e_dummyload_11], sont connectées en parallèle. Cela signifie que le courant traversant chaque résistance individuelle est $1/11$ du courant total. Ainsi, la puissance sur chaque résistance n'est également que $1/11$ de la puissance totale.

Donc, la puissance totale admissible est $11 \cdot \qty{5}{\watt} =\qty{55}{\watt}$.

<margin>
[picture:1014:e_dummyload_11:Dummyload composé de 11 résistances de même valeur]
</margin>
