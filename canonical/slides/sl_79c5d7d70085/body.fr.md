---

* Le signal de modulation est appliqué à la porteuse en modifiant sa fréquence
* L'amplitude de la porteuse n'est pas modifiée et reste idéalement constante

<left>
[picture:711:n_fm_wasserfall:Signal d'une émission radioamateur en FM (parole)]
</left>
<right>
[picture:357:n_fm_frequenzmodulation:Modulation de fréquence]
</right>

---
[question:NE301]

---
[question:NE302]

---
[question:NE303]

---

## Excursion de fréquence porteuse

* Plus on parle fort dans le microphone, plus la variation de la fréquence porteuse est grande
* La bande passante occupée par l'émission augmente également
* La valeur maximale de la variation de la fréquence porteuse est appelée *excursion de fréquence porteuse* ou simplement *excursion*
* En pratique, on utilise la FM en bande étroite (anglais Narrow-FM, abrégé NFM) avec une bande passante de $\qty{12}{\kilo\hertz}$

<note>
Parler plus fort dans le microphone &rarr; l'amplitude du signal de modulation augmente
Respecter le plan de bandes, où une bande passante maximale de 12 kHz peut être occupée.
</note>

---

## Excursion de fréquence porteuse et bande passante
* L'excursion, comme la bande passante, est exprimée en $\unit{\hertz}$, mais ce n'est pas la même chose
* Excursion : variation maximale de la fréquence porteuse
* $\text{Bande passante} \approx 2 \cdot (\text{Excursion} + \text{Bande passante BF})$

<note>
Exemple : signal BF avec une bande passante de $\qty{3}{\kilo\hertz}$, modulé avec une excursion de $\qty{3}{\kilo\hertz}$

$2 \cdot (\qty{3}{\kilo\hertz} + \qty{3}{\kilo\hertz}) = \qty{12}{\kilo\hertz}$
</note>

---

[question:NE306]

<note>
Sur les équipements radio plus anciens, l'excursion est peut-être fixée à $\qty{25}{\kilo\hertz}$.
</note>

---

[question:NE304]

<note>
* Attention : l'amplitude du signal de modulation est modifiée !
* L'amplitude de la porteuse ne change pas.
* En cas de perturbations, le volume du signal vocal ne fluctue pas.
</note>
