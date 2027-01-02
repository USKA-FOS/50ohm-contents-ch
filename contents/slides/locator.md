## Énoncé du problème

* Indiquer sa position, par exemple pour des mesures de distance
* Il n'y a pas toujours une ville à proximité
* Les coordonnées GPS sont trop longues
* Souvent, une position approximative suffit

---

## Locator Maidenhead

<left>
* La surface de la terre est divisée en $\num{18662400}$ cases
* Une case correspond en Suisse grossièrement à $\qty{6}{\kilo\meter}\times\qty{5}{\kilo\meter}$
* Ces cases sont appelées Subsquares
* Les niveaux supérieurs sont les Squares et les Fields
</left>
<right>
[photo:4:n_locator_welt:Locator Maidenhead dans le monde. Données cartographiques © contributeurs OpenStreetMap, SRTM. Représentation cartographique © OpenTopoMap (CC-BY-SA)]
</right>

<note>
* nommé d'après la *ville de Maidenhead*, située à l'ouest de Londres au Royaume-Uni.
* Une conférence technique de l'IARU s'y est tenue en 1980, réformant le système de locator QRA utilisé précédemment.
</note>

---
[photo:1010:n_locator_jn:Le Field JN du système de locator Maidenhead. Données cartographiques © contributeurs OpenStreetMap]

<note>
Les Squares du Field JN sont affichés
</note>

--- style="font-size: 0.7em;"
## Niveaux du locator Maidenhead

| X: Désignation | l: Traduction | l: Désignation alternative | c: | c: Exemple |
| Field | Champ | Plus grand champ | AA-RR | JN |
| Square | Carré | Grand champ | 00-99 | 36 |
| Subsquare | Sous-carré | Petit champ | AA-XX | RW |
[table:n_locator_stufen:Les différents niveaux du locator Maidenhead]

<fragment>
Cela donne par exemple *JN36RW* pour le Palais fédéral à Berne
</fragment>
<note>
* Des champs encore plus petits sont possibles
* [Carte interactive](https://f5len.org/tools/locator/)
</note>

---
[question:BE111]

