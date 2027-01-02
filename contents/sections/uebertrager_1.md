Pourquoi existe-t-il un réseau de *tension alternative* de $\qty{230}{\volt}$ ? La *tension alternative* présente un *avantage* décisif par rapport à la *tension continue* : elle peut être facilement convertie à d'autres valeurs de *tension* à l'aide de *transformateurs*, et ce avec de faibles pertes. Cela permet une *adaptation* efficace de la *tension* pour la *transmission* et l'utilisation.

Grâce à l'induction mutuelle (contre-induction) entre bobines, l'énergie peut être transférée entre deux bobines avec une *tension alternative*, comme le montre la figure [ref:e_netztrafo]. Un nouvel élément est créé, le *transformateur*, abrégé *trafo*. Il est constitué de deux bobines couplées magnétiquement par un noyau en fer ou en ferrite. Pour distinguer les côtés, on parle du côté *primaire* avec le *nombre de spires* $N_P$ et du côté secondaire avec le *nombre de spires* $N_S$.

<margin>
[picture:1017:e_netztrafo:Schéma d'un transformateur]
</margin>

<margin>
[photo:239:e_Trafo mit getrennten Wicklungen:Transformateur avec enroulements visibles séparés]
</margin>

Un *transformateur* sert à convertir une haute *tension alternative*, par exemple $\qty{230}{\volt}$, en une *tension alternative* plus basse, par exemple $\qty{13,8}{\volt}$. Un *transformateur* ne peut transmettre que des *tensions alternatives*. Si l'on applique par erreur une *tension continue* à un *transformateur*, celui-ci agit comme un court-circuit en raison de la faible résistance ohmique de l'enroulement primaire. Le *transformateur* peut alors surchauffer fortement et, dans le pire des cas, griller.

---

Le *rapport de transformation* d'un *transformateur* peut être exprimé comme suit :

$r = \frac{N_P}{N_S} = \frac{U_P}{U_S}$

Le *rapport* des *nombres de spires* correspond donc au *rapport* des *tensions*. En réarrangeant cette équation fondamentale, on peut calculer à la fois les *tensions* $U$ et les *nombres de spires* $N$ du côté primaire ou secondaire.

<indepth>
Ces relations sont valables pour le cas idéal d'un *transformateur* non chargé, c'est-à-dire pour le cas dit à vide. Le vide signifie qu'aucune charge n'est connectée au côté secondaire.
</indepth>

[question:EC401]

Nous calculons :

$\begin{align*}r = \frac{15}{1} = 15 &= \frac{\qty{230}{\volt}}{U_S} &\quad\quad\quad &|~\cdot~U_S\\[1.5ex]15 \cdot U_S &= \qty{230}{\volt} &\quad\quad\quad &|~:~15\\[1.5ex]U_S &= \frac{\qty{230}{\volt}}{15} = \qty{15,33}{\volt}\end{align*}$

[question:EC402]

Nous constatons d'abord que $N_P = 5\cdot N_S$ et que $U_P = \qty{230}{\volt}$ est donné. On cherche à nouveau la *tension* $U_S$.

$r = \frac{5\cdot N_S}{N_S} = \frac{\qty{230}{\volt}}{U_S}$ 

Les $N_S$ s'annulent, il ne reste donc que :

$r = 5 = \frac{\qty{230}{\volt}}{U_S}$ 

Nous multiplions les deux côtés par $U_S$ et divisons les deux côtés par 5.

$U_S = \frac{\qty{230}{\volt}}{5} = \qty{46}{\volt}$ 

Dans la question suivante, c'est le *nombre de spires* secondaire qui est recherché.

[question:EC403]

Données : $N_P=600$, $U_P=\qty{230}{\volt}$ et $U_S=\qty{11,5}{\volt}$. On cherche le *nombre de spires* secondaire $N_S$.

$\frac{600}{N_S} = \frac{\qty{230}{\volt}}{\qty{11,5}{\volt}}$ 

Cela se simplifie en :

$\frac{600}{N_S} = 20$ 

Nous multiplions les deux côtés par $N_S$ et divisons les deux côtés par $20$.

$N_S = \frac{600}{20} = 30$

Le *transformateur* suivant augmente la *tension de sortie* $U_S$, donc le *nombre de spires* secondaire doit être supérieur au *nombre de spires* primaire.

[question:EC404]

Données : $N_P= 150$, $U_P=\qty{45}{\volt}$ et  $U_S=\qty{180}{\volt}$. On cherche $N_S$.

Nous substituons :

$ \frac{150}{N_S} = \frac{\qty{45}{\volt}}{\qty{180}{\volt}}$

Cela se simplifie en

$ \frac{150}{N_S} =0,25 $

Nous multiplions à nouveau les deux côtés par $N_S$ et divisons les deux côtés par $0,25$.

$ N_S= \frac{150}{0,25} = 600$