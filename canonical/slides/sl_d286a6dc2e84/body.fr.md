## Période

<left>
* Durée d’une oscillation complète
* Nécessaire pour déterminer la fréquence, par exemple avec un oscilloscope
</left>
<right>
[picture:790:e_periode_amplitude:Période et amplitude dans une oscillation sinusoïdale]
</right>

---

* La période est inversement proportionnelle à la fréquence
* Symbole T, unité seconde (s)

<fragment>
$T = \dfrac{1}{f} \Rightarrow f = \dfrac{1}{T}$
</fragment>
---

[include:applet_sinus_amplitude_und_periode]

---

[question:EB408]

---

## Lire la durée d’une période

<left>
* Compter les carreaux d’une période complète au passage par zéro
* Multiplier par l’unité de temps
* Avec 8 carreaux et $\qty{2}{\milli\second}$ par carreau $\rightarrow 8 \cdot \qty{2}{\milli\second} = \qty{16}{\milli\second}$
</left>
<right>
[picture:36:e_sinuswelle_oszilloskop:Une onde sinusoïdale sur l’écran d’un oscilloscope]
</right>

---
[question:EI301]
---
[question:EI305]
---

## Déterminer la fréquence

$f = \dfrac{1}{T}$

Déterminer d’abord la durée d’une période, puis calculer la fréquence

---
[question:EB410]
<note>
* Méthode de résolution sur la diapositive suivante
</note>
---
### Méthode de résolution

Une période fait 4 carreaux
$T = 4 \cdot \qty{5}{\milli\second} = \qty{20}{\milli\second}$
$f = \dfrac{1}{T} = \dfrac{1}{\qty{20e-3}{\second}} = $
$0,05 \cdot \frac{1}{\qty{10^{-3}}{\second}} = 0,05 \cdot \qty{10^3}{\hertz} = \qty{0,05}{\kilo\hertz} = \qty{50}{\hertz}$
---
[question:EI302]
---
[question:EI306]
--- 
[question:EB409]
<note>
* Méthode de résolution sur la diapositive suivante
</note>
---
### Méthode de résolution

Une période fait 4 carreaux
$T = 4 \cdot \qty{3}{\micro\second} = \qty{12}{\micro\second}$
$\begin{split} f &= \dfrac{1}{T} = \dfrac{1}{\qty{12e-6}{\second}}\\ &= 0,0833 \cdot \dfrac{1}{\qty{10^{-6}}{\second}} = 0,0833 \cdot \qty{10^6}{\hertz}\\ &= \qty{0,0833}{\mega\hertz} = \qty{83,3}{\kilo\hertz} \end{split}$
---
[question:EB411]
---
## Distorsions BF
<left>
* Parfois, les signaux sont déformés involontairement.
* Cela se produit par exemple lorsqu’une tension d’entrée trop élevée est injectée dans un amplificateur.
* On dit alors que l’amplificateur est surmodulé et son signal de sortie est distordu.
* Cela peut être rendu visible avec un oscilloscope.
</left>
<right>
[photo:215:e_oszilloskop_verzerrt:signal d’entrée sinusoïdal (en haut) et signal de sortie distordu d’un amplificateur surmodulé]
</right>
---
[question:EI304]