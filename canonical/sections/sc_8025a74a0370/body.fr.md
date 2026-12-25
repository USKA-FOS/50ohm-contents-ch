Dans le recueil de formules, nous trouvons la formule suivante pour le calcul de la fréquence de coupure des circuits RC, par exemple des filtres passe-haut ou passe-bas :

$f_g = \frac{1}{2 \pi \cdot R \cdot C}$

Avec cette formule, nous pouvons résoudre une série de questions d'examen.

<indepth>
Pour les lecteurs intéressés par les mathématiques : la formule de la fréquence de coupure d'un circuit RC peut également être dérivée en considérant les impédances complexes de la résistance et du condensateur. Nous considérons le passe-bas RC comme un diviseur de tension dépendant de la fréquence.

[picture:175:a_rc_tiepass:Passe-bas RC comme diviseur de tension dépendant de la fréquence]

Pour le rapport entre la tension de sortie et la tension d'entrée, nous avons :

$\frac{|U_A|}{|U_E|} = \frac{|X_C|}{|R + X_C|}$

La réactance capacitive du condensateur est :

$X_C = \frac{1}{j\omega C}$

Ce qui donne :

$\frac{|U_A|}{|U_E|} = \frac{\left|\frac{1}{j\omega C}\right|}{\left|R + \frac{1}{j\omega C}\right|}$

Pour les modules, nous obtenons :

$\frac{|U_A|}{|U_E|} = \frac{\frac{1}{\omega C}}{\sqrt{R^2 + \frac{1}{\omega^2 C^2}}}$

En multipliant le numérateur et le dénominateur par $\omega C$, l'expression se simplifie en :

$\frac{|U_A|}{|U_E|} = \frac{1}{\sqrt{1 + R^2\omega^2 C^2}}$

La fréquence de coupure est définie de telle sorte que la tension de sortie soit tombée au facteur $\frac{1}{\sqrt{2}} \approx 0{,}707$ de la valeur initiale. Cela correspond à environ $\qty{70}{\percent}$ de la valeur initiale, soit une chute de niveau de $\qty{3}{\dB}$.

$\frac{|U_A|}{|U_E|} = \frac{1}{\sqrt{2}}$

Il s'ensuit que :

$\frac{1}{\sqrt{1 + R^2\omega^2 C^2}} = \frac{1}{\sqrt{2}}$

Ainsi, il faut que :

$R^2\omega^2 C^2 = 1$

donc :

$\omega R C = 1$

Avec $\omega = 2\pi f$, on obtient :

$2\pi f_g R C = 1$

D'où, pour la fréquence de coupure :

$f_g = \frac{1}{2\pi R C}$
</indepth>

[question:AD201] 
[question:AD202] 
[question:AD203] 

---

La réponse en fréquence en module d'un circuit oscillant série composé d'une résistance, d'une bobine et d'un condensateur, comme représenté sur la figure [ref:a_serienschwingkreis], se calcule selon la formule suivante :
  
$Z = \sqrt{R^2+\left(X_\text{L} - X_\text{C}\right)^2}$

<margin>
[picture:181:a_serienschwingkreis:Circuit oscillant série]
</margin>

---

Lorsque la réactance de la bobine est égale à la réactance du condensateur, c'est-à-dire $X_\text{L} = X_\text{C}$, alors l'impédance devient :

$Z=\sqrt{R^2+\left(0\right)^2}=\sqrt{R^2}=R$

Dans ce cas, il s'agit de la *fréquence de résonance* $f_0$ du circuit oscillant, pour laquelle l'impédance n'est déterminée que par la résistance ohmique. Aux fréquences supérieures et inférieures à la fréquence de résonance, l'impédance est plus grande que la résistance ohmique, car soit la bobine, soit le condensateur a une réactance plus élevée. La figure [ref:a_serienschwingkreis_frequenzgang] montre la réponse en fréquence en module d'un circuit oscillant série, où la fréquence de résonance est clairement visible. Aux fréquences supérieures et inférieures à la fréquence de résonance, nous avons donc, pour le circuit oscillant série, une impédance totale élevée. À haute fréquence, la bobine a une impédance élevée. À basse fréquence, le condensateur a une impédance élevée.

<margin>
[picture:1037:a_serienschwingkreis_frequenzgang:Réponse en fréquence en module d'un circuit oscillant série]
</margin>

[question:AD206]
[question:AD207] 
[question:AD204] 

Pour les circuits oscillants parallèles et série, en résonance, comme montré ci-dessus, la relation suivante s'applique donc :

$X_\text{C} = X_\text{L}$

Si nous substituons maintenant les formules des réactances de la bobine et du condensateur dans l'équation ci-dessus, nous obtenons :

$2\pi f \cdot L = \frac{1}{2\pi f \cdot C}$
  
Ainsi, on obtient la formule : 
  
$f_0 = \frac{1}{2\pi \sqrt{L\cdot C}}$

---

Cette formule s'appelle la formule de Thomson et s'applique aussi bien aux circuits oscillants parallèles que série. Dans le recueil de formules, nous la trouvons sous le thème « circuits oscillants ». Elle indique que la fréquence de résonance d'un circuit oscillant ne dépend que de l'inductance de la bobine et de la capacité du condensateur. Les résistances ohmiques et les pertes n'ont aucune influence sur la fréquence de résonance. Avec cette formule, nous pouvons calculer la fréquence de résonance des circuits oscillants.

<indepth>
Cependant, les résistances ohmiques dans les circuits oscillants parallèles et série affectent le facteur de qualité ($Q$) et donc la bande passante ($B$) du circuit oscillant – nous y reviendrons plus en détail plus tard.
</indepth>


[question:AD208] 
[question:AD209]
[question:AD210] 

---

La fréquence de résonance des circuits oscillants parallèles se calcule exactement comme pour les circuits oscillants série avec la formule de Thomson mentionnée précédemment.

[question:AD211] 
[question:AD212] 

---

Pour modifier la fréquence de résonance des circuits oscillants, on peut soit modifier l'inductance de la bobine, soit la capacité du condensateur dans le circuit oscillant.
Comme on peut le voir dans la formule de Thomson, les grandeurs $L$ et $C$ se trouvent chacune sous la barre de fraction. Ainsi, une augmentation de $L$ ou $C$ provoque une réduction de la fréquence du circuit oscillant, car le dénominateur de la formule devient plus grand. À l'inverse, une diminution de $L$ ou $C$ entraîne une augmentation de la fréquence de résonance du circuit oscillant.

<indepth>
La racine carrée n'a aucune influence sur cette relation, car la racine d'un nombre plus grand est également un nombre plus grand. Cependant, la relation n'est pas linéaire.
</indepth>

L'inductance d'une bobine peut être augmentée en augmentant le nombre de spires, en rapprochant les spires ou en introduisant un noyau en ferrite.
Inversement, l'inductance d'une bobine peut être réduite en diminuant le nombre de spires, en écartant les spires, en retirant un noyau en ferrite ou en introduisant un noyau en cuivre. La capacité des condensateurs peut être influencée par le remplacement ou l'utilisation de condensateurs ajustables ou variables.

Avec ces connaissances, nous pouvons maintenant répondre aux questions suivantes.

[question:AD213] 
[question:AD214] 
[question:AD215] 
[question:AD216] 
[question:AD217] 

Une combinaison de circuits oscillants parallèles et série peut, avec un agencement approprié, être utilisée comme filtre passe-bande. En résonance, les circuits oscillants parallèles se comportent comme des résistances de haute valeur et le circuit oscillant série comme une résistance de faible valeur.

[question:AD205]

La bande passante des filtres et des passe-bandes est souvent donnée par rapport à une valeur d'atténuation spécifique. L'atténuation décrit la mesure dans laquelle un signal est affaibli par rapport au passage maximal.

Habituellement, la *bande passante* d'un filtre est définie par le point dit $\qty{-3}{\dB}$.

Au point $\qty{-3}{\dB}$, on a :

- Seulement la moitié de la puissance passe à travers le filtre
- La tension de signal est encore environ $0{,}7$ fois la valeur maximale

La bande passante résulte de la différence entre la fréquence de coupure supérieure et inférieure à $\qty{-3}{\dB}$ :

$ B = f_\mathrm{o} - f_\mathrm{u} $

Où :

- $f_\mathrm{o}$ : fréquence de coupure supérieure
- $f_\mathrm{u}$ : fréquence de coupure inférieure

[question:AD220]

La bande passante à $\qty{-3}{\dB}$ est utilisée pour décrire l'adéquation d'un filtre à certains modes de fonctionnement :

- Filtre à bande étroite d'environ $\qty{500}{\hertz}$ de bande passante : adapté pour la CW (télégraphie)
- Filtre plus large d'environ $\qty{2,7}{\kilo\hertz}$ de bande passante : adapté pour la transmission vocale SSB

[question:AD221] 
[question:AD222]

Pour la question suivante, il ne faut pas lire le point $\qty{-3}{\dB}$, mais la bande passante au point $\qty{-60}{\dB}$.

[question:AD219]

Le facteur de qualité d'un circuit oscillant (en anglais Q-factor) est déterminé par le rapport des réactances de la capacité et de l'inductance en résonance à la résistance de perte ohmique. Si un circuit oscillant ne contenait aucune résistance de perte ohmique, son facteur Q serait infini. Cependant, les composants réels ont toujours des pertes. Les inductances ont toujours une résistance de perte ohmique, les capacités ont des pertes diélectriques qui se manifestent également comme une résistance ohmique. Plus les résistances ohmiques dans un circuit oscillant sont grandes, plus son facteur Q est faible. Pour les filtres à haute sélectivité et à flancs raides, on utilise souvent des filtres à quartz.

Pour le calcul du facteur Q, nous utilisons les formules correspondantes du recueil de formules, selon qu'il s'agit d'un circuit oscillant parallèle ou série :

Pour le circuit oscillant série, en résonance ($X_\text{L} = X_\text{C}$) :

$Q = \frac{f_0}{B} = \frac{X_\text{L}}{R_\text{S}}$

Pour le circuit oscillant parallèle, en résonance ($X_\text{L} = X_\text{C}$) :

$Q = \frac{f_0}{B} = \frac{R_\text{P}}{X_\text{L}}$

[question:AD225]


---

Conformément à l'exemple de calcul ci-dessus, nous pouvons maintenant aussi calculer le facteur de qualité du circuit oscillant parallèle. La fréquence de résonance est calculée comme dans l'exemple précédent. Il faut cependant noter que pour le calcul de $Q$, il faut utiliser la formule pour le circuit oscillant parallèle :

$Q = \frac{f_0}{B} = \frac{R_\text{P}}{X_\text{L}}$

[question:AD226]

La bande passante des circuits oscillants parallèles et série peut maintenant également être simplement calculée à partir de la fréquence de résonance du circuit oscillant et de son facteur de qualité comme suit (formule dans le recueil de formules) :

$Q = \frac{f_0}{B}$

En réarrangeant la formule, on obtient la bande passante $B$ :

$B = \frac{f_0}{Q}$

La formule mentionnée ci-dessus s'applique aussi bien au circuit oscillant série qu'au circuit oscillant parallèle !

[question:AD224]

En conséquence, la question suivante peut maintenant être calculée étape par étape avec les connaissances décrites précédemment.
[question:AD223]

---

Pour la transmission de signaux entre étages de circuits ainsi que dans les filtres des émetteurs et récepteurs, on utilise souvent des circuits oscillants couplés. Ici, deux circuits oscillants sont couplés inductivement ou capacitivement. La figure [ref:a_gekoppelte_schwingkreise] montre un couplage inductif. Ce couplage peut, selon l'application, être

- *faible* (d),
- *sous-critique* (c),
- *critique* (b) ou
- *sur-critique* (a).

Le degré de couplage détermine l'influence mutuelle et donc la bande passante et la courbe de transmission de l'ensemble du montage.

<margin>
[picture:184:a_gekoppelte_schwingkreise:Couplage de circuits oscillants]
</margin>

Avec un couplage faible et sous-critique, il y a à peine d'influence mutuelle ; en revanche, la perte d’insertion du montage est relativement élevée et la bande passante relativement faible.

Avec un couplage critique, les deux circuits oscillants s'influencent mutuellement de telle sorte qu'une courbe de transmission plate avec une faible atténuation se forme dans la bande passante et qu'elle est complètement plate (plateau) dans la bande passante souhaitée. La bande passante du montage est ici plus grande qu'avec un couplage faible et sous-critique. Un couplage critique est également facilement reconnaissable à cela.

Avec un couplage sur-critique, l'influence mutuelle des deux circuits oscillants est très forte, ce qui entraîne un fort changement des deux fréquences de résonance et donc une grande bande passante. Cela déforme fortement la courbe de transmission dans la bande passante, et deux points de résonance se forment à gauche et à droite de la fréquence centrale. La courbe de transmission présente un « creux ». Un couplage sur-critique est facilement reconnaissable à cela.

[question:AD227] 
[question:AD228] 
[question:AD229] 