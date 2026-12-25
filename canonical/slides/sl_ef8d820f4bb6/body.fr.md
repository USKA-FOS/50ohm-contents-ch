[picture:810:doppelsuper_blockschaltbild:Schéma bloc d'un double superhétérodyne]

1. Partie HF avec présélection
2. Premier mélangeur avec VFO
3. Premier amplificateur FI avec filtre roofing
4. Deuxième mélangeur avec CO

--- data-transition="none"
[picture:810:doppelsuper_blockschaltbild:Schéma bloc d'un double superhétérodyne]

5. Deuxième amplificateur FI avec filtre
6. Troisième mélangeur comme détecteur de produit ou démodulateur éventuellement avec BFO
7. Amplificateur BF

--- data-transition="none"
[picture:810:doppelsuper_blockschaltbild:Schéma bloc d'un double superhétérodyne]

* Utilisation de deux fréquences intermédiaires
* Première FI élevée $\rightarrow$ bonne suppression de la fréquence image
* Deuxième FI basse $\rightarrow$ haute sélectivité

---
* Après la 1re FI, il y a un filtre d'entrée avant le 2e mélangeur
* La fréquence image peut être bien supprimée grâce à un grand écart
* Après la 2e FI, un filtre à haut facteur de qualité
* Peut être bien réalisé pour les basses fréquences
* Éloigner la FI et la fréquence de réception souhaitée $\rightarrow$ éviter la réception directe de la FI
* La 1re FI devrait être le double de la fréquence de réception maximale

---
[question:AF112]
---
[question:AF113]
---
[question:AF114]
---
### Filtre roofing

* Après le 1er mélangeur, un filtre étroit (*filtre roofing*)
* Accordé sur la 1re FI
* Bande passante au moins aussi grande que la plus grande bande passante de réception nécessaire

---
[question:AF116]
---
[question:AF209]
---
[question:AF117]
---
### Fréquences des oscillateurs
* Les fréquences des oscillateurs sont respectivement au-dessus ou en dessous de la fréquence d'entrée souhaitée
* Il existe deux possibilités de solution pour chaque mélangeur

<fragment>
1. $f_\text{OSZ} = f_\text{ZF}\,+\,f_\text{E}$
2. $f_\text{OSZ} = f_\text{ZF}\,-\,f_\text{E}$
</fragment>

---
[question:AF210]
--- style="font-size: smaller;"
#### Démarche de résolution
* donné : $f_\text{E} = 3\dots\qty{30}{\mega\hertz}$
* donné : $f_\text{ZF1} = \qty{50}{\mega\hertz}$
* recherché : $f_\text{OSZ}$

<fragment>
$f_\text{ZF} = |f_\text{E} − f_\text{OSZ}| \Rightarrow f_\text{OSZ} = f_\text{ZF} \pm f_\text{E}$
</fragment>
<fragment>
<left>
1re solution :
$\begin{split}f_\text{OSZ} &= f_\text{ZF} \, + \, f_\text{E}\\ &= \qty{50}{\mega\hertz} \, + \, 3\dots\qty{30}{\mega\hertz}\\ &= 53\dots\qty{80}{\mega\hertz}\end{split}$
</left>
</fragment>
<fragment>
<right>
2e solution :
$\begin{split}f_\text{OSZ} &= f_\text{ZF} \, - \, f_\text{E}\\ &= \qty{50}{\mega\hertz} \, - \, 3\dots\qty{30}{\mega\hertz}\\ &= 47\dots\qty{20}{\mega\hertz}\end{split}$
</right>
</fragment>
---
[question:AF120]
--- style="font-size: smaller;"
### Démarche de résolution
<left>
* donné : $f_\text{E} = \qty{3,65}{\mega\hertz}$
* donné : $f_\text{ZF1} = \qty{50}{\mega\hertz}$
</left>
<right>
* donné : $f_\text{ZF2} = \qty{9}{\mega\hertz}$
* donné : $f_\text{NF} = \qty{455}{\kilo\hertz}$
</right>
* recherché : $f_\text{OSZ}$ pour $f_\text{VFO}$, $f_\text{CO1}$, $f_\text{CO2}$

<fragment>
$f_\text{ZF1} = \begin{cases}f_\text{E}\,+\,f_\text{OSZ}\\ f_\text{OSZ}\,-\,f_\text{E}\\ f_\text{E}\,-\,f_\text{OSZ}\end{cases} \Rightarrow f_\text{OSZ} = \begin{cases}f_\text{ZF}\,-\,f_\text{E}\\ f_\text{E}\,+\,f_\text{ZF}\\ f_\text{E}\,-\,f_\text{ZF}\end{cases}$
</fragment>
<fragment>
$\small f_\text{VFO} = \begin{cases}f_\text{ZF1}\,-\,f_\text{E} = \qty{50}{\mega\hertz}\,-\,\qty{3,65}{\mega\hertz} = \qty{46,35}{\mega\hertz}\\ f_\text{E}\,+\,f_\text{ZF1} = \qty{3,65}{\mega\hertz}\,+\,\qty{50}{\mega\hertz} = \qty{53,65}{\mega\hertz}\\ f_\text{E}\,-\,f_\text{ZF1} = \qty{3,65}{\mega\hertz}\,-\,\qty{50}{\mega\hertz} = \cancel{\qty{-46,35}{\mega\hertz}}\end{cases}$
</fragment>
--- style="font-size: smaller;"
<fragment>
$\small f_\text{CO1} = \begin{cases}f_\text{ZF2}\,-\,f_\text{ZF1} = \qty{9}{\mega\hertz}\,-\,\qty{50}{\mega\hertz} = \cancel{\qty{-41}{\mega\hertz}}\\ f_\text{ZF1}\,+\,f_\text{ZF2} = \qty{50}{\mega\hertz}\,+\,\qty{9}{\mega\hertz} = \qty{59}{\mega\hertz}\\ f_\text{ZF1}\,-\,f_\text{ZF2} = \qty{50}{\mega\hertz}\,-\,\qty{9}{\mega\hertz} = \qty{41}{\mega\hertz}\end{cases}$
</fragment>
<fragment>
$\small f_\text{CO2} = \begin{cases}f_\text{NF}\,-\,f_\text{ZF2} = \qty{455}{\kilo\hertz}\,-\,\qty{9}{\mega\hertz} = \cancel{\qty{-8,545}{\mega\hertz}}\\ f_\text{ZF2}\,+\,f_\text{NF} = \qty{9}{\mega\hertz}\,+\,\qty{455}{\kilo\hertz} = \qty{9,455}{\mega\hertz}\\ f_\text{ZF2}\,-\,f_\text{NF} = \qty{9}{\mega\hertz}\,-\,\qty{455}{\kilo\hertz} = \qty{8,545}{\mega\hertz}\end{cases}$
</fragment>
<fragment>
VFO : $\bold{\qty{46,35}{\mega\hertz}} \And \qty{53,65}{\mega\hertz}$, CO1 : $\bold{\qty{41}{\mega\hertz}} \And \qty{59}{\mega\hertz}$, CO2 : $\qty{8,545}{\mega\hertz} \And \bold{\qty{9,455}{\mega\hertz}}$
</fragment>
---
[question:AF118]
--- style="font-size: smaller;"
#### Démarche de résolution
<left>
* donné : $f_\text{E} = \qty{21,1}{\mega\hertz}$
* donné : $f_\text{ZF1} = \qty{9}{\mega\hertz}$
</left>
<right>
* donné : $f_\text{ZF2} = \qty{460}{\kilo\hertz}$
</right>
* recherché : $f_\text{VFO} \gt f_\text{E}$, $f_\text{CO} \lt f_\text{ZF1}$ (CO = XO dans la question)

<fragment>
$f_\text{ZF} = \begin{cases}f_\text{OSZ}\,-\,f_\text{E}\\ f_\text{E}\,-\,f_\text{OSZ}\end{cases} \Rightarrow f_\text{OSZ} = \begin{cases}f_\text{E}\,+\,f_\text{ZF}\\ f_\text{E}\,-\,f_\text{ZF}\end{cases}$
</fragment>
<fragment>
$f_\text{VFO} = f_\text{E}\,+\,f_\text{ZF1} = \qty{21,1}{\mega\hertz}\,+\,\qty{9}{\mega\hertz} = \qty{30,1}{\mega\hertz}$
</fragment>
<fragment>
$f_\text{CO} = f_\text{ZF1}\,-\,f_\text{ZF2} = \qty{9}{\mega\hertz}\,-\,\qty{460}{\kilo\hertz} = \qty{8,54}{\mega\hertz}$
</fragment>

---
[question:AF119]
--- style="font-size: smaller;"
#### Démarche de résolution
<left>
* donné : $f_\text{E} = \qty{28}{\mega\hertz}$
* donné : $f_\text{ZF1} = \qty{10,7}{\mega\hertz}$
</left>
<right>
* donné : $f_\text{ZF2} = \qty{460}{\kilo\hertz}$
</right>
* recherché : $f_\text{VFO} \gt f_\text{E}$, $f_\text{CO} \gt f_\text{ZF1}$ (CO = XO dans la question)

<fragment>
$f_\text{ZF} = \begin{cases}f_\text{OSZ}\,-\,f_\text{E}\\ f_\text{E}\,-\,f_\text{OSZ}\end{cases} \Rightarrow f_\text{OSZ} = \begin{cases}f_\text{E}\,+\,f_\text{ZF}\\ f_\text{E}\,-\,f_\text{ZF}\end{cases}$
</fragment>
<fragment>
$f_\text{VFO} = f_\text{E}\,+\,f_\text{ZF1} = \qty{28}{\mega\hertz}\,+\,\qty{10,7}{\mega\hertz} = \qty{38,70}{\mega\hertz}$
</fragment>
<fragment>
$f_\text{CO} = f_\text{ZF1}\,+\,f_\text{ZF2} = \qty{10,7}{\mega\hertz}\,+\,\qty{460}{\kilo\hertz} = \qty{11,16}{\mega\hertz}$
</fragment>
