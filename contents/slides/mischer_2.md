## Caractéristiques de commande

<left>
[picture:804:mischer_linear_vs_nichtlinear:Résistance linéaire et diode non linéaire]
Les caractéristiques de commande peuvent être linéaires ou non linéaires
</left>
<right>
* Dans la région linéaire, aucune distorsion ne se produit
* Comportement mathématique comme une addition
</right>

---
### Région non linéaire

* Dans la région non linéaire, le signal d'entrée est distordu par la caractéristique de commande
* Comportement mathématique comme une multiplication
* C'est pourquoi un processus de mélange a toujours lieu dans la région non linéaire
* Les produits de mélange génèrent toujours des fréquences supplémentaires dans le signal de sortie

---
[question:AF212]
--- style="font-size: smaller;"
## Mélangeur en anneau

<left>
[picture:805:mischer_ringmischer:Mélangeur équilibré, mélangeur en anneau ou encore modulateur en anneau]
</left>
<right>
* Seul le produit de mélange doit apparaître à la sortie d'un mélangeur
* Les produits de mélange indésirables et les signaux d'entrée doivent être supprimés au maximum
* 4 diodes en configuration en anneau
* L'oscillateur sur $U_2$ rend toujours deux diodes conductrices
* $U_1$ atteint la sortie alternativement directement et avec polarité inversée (inverseur de polarité)
</right>
<note>
Ne pas confondre avec le montage en pont !
</note>

--- style="font-size: smaller;"
[include:applet_ringmodulator]

<note>
* L'applet montre séparément les deux états de commutation du modulateur en anneau
* Tensions de seuil des diodes négligées, transformateur supposé 1:1
* Pour $U_2$, une tension rectangulaire est supposée, la commutation est dure
* Un filtre de sortie doit ensuite filtrer les hautes fréquences ainsi générées
</note>

---
[question:AF213]
---
[question:AF214]
