--- style="font-size: 0.8em;"
## Transformation d'impédance dans le câble d'alimentation

* Une impédance caractéristique différente de la résistance de charge entraîne, outre des ondes stationnaires, une transformation d'impédance
* La source de signal « voit » des résistances différentes aux extrémités du câble
* Les lignes de $\lambda/4$ transforment les résistances actives faibles en grandes et les grandes en faibles
* Les lignes de $\lambda/2$ ne provoquent pas de transformation d'impédance

---
[question:AG410]

---
[question:AG409]

---
[question:AG412]

---
[question:AG416]
---

## Alimentation des dipôles demi-onde et onde entière

<left>
[picture:312:a_impedanztransformation_speiseleitung:Dipôle demi-onde avec transformation d'impédance via la ligne d'alimentation]
</left>
<right>
* Dipôle demi-onde : alimenté par le courant (faible impédance)
* Dipôle onde entière : alimenté par la tension (haute impédance)
</right>

---
[question:AG413]

---
[question:AG414]

---
[question:AG415]
---

## Calcul de l'impédance caractéristique
* Pour une transformation d'impédance ciblée, on a : $Z = \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}$
* L'impédance caractéristique est la moyenne géométrique de la résistance d'alimentation et de la résistance de charge

---
[question:AG417]
---
## Méthode de résolution
* donné : $Z_\mathrm{A} = \qty{60}{\ohm}$
* donné : $Z_\mathrm{E} = \qty{240}{\ohm}$
* recherché : $Z$

<fragment>
$\begin{split}Z &= \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}\\ &= \sqrt{\qty{240}{\ohm} \cdot \qty{60}{\ohm}}\\ &= \qty{120}{\ohm}\end{split}$ 
</fragment>
---
[question:AG418]
---
## Méthode de résolution
* donné : $Z_\mathrm{A} = \qty{240}{\ohm}$
* donné : $Z_\mathrm{E} = \qty{600}{\ohm}$
* recherché : $Z$

<fragment>
$\begin{split}Z &= \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}\\ &= \sqrt{\qty{600}{\ohm} \cdot \qty{240}{\ohm}}\\ &\approx \qty{380}{\ohm}\end{split}$ 
</fragment>
--- style="font-size: 0.8em;"

## Adaptation d'impédance avec des filtres en Pi

<left>
[picture:425:a_impedanztransformation_pi_filter:Filtre en Pi pour la transformation d'impédance]
</left>
<right>
* Des bobines et des condensateurs sont utilisés pour l'adaptation d'impédance
* Les filtres en Pi agissent comme des passe-bas et transforment l'impédance
* Ils peuvent être utilisés comme accordeur d’antenne
</right>

<note>
Le nom « filtre en Pi » vient de la disposition des composants, qui rappelle la lettre grecque $\pi$. Ce nom n'a rien à voir avec le nombre Pi.
</note>

---
[question:AG406]
