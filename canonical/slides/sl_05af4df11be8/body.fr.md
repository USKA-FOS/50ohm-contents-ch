## Problématique

* Indiquer un emplacement, par exemple pour des mesures de distance
* Il n'y a pas toujours une ville à proximité
* Les coordonnées GPS sont trop longues
* Souvent, un emplacement approximatif est suffisant

---

## Locator Maidenhead

<left>
* La surface de la terre est divisée en $\num{18662400}$ cases
* Une case correspond en Suisse à environ $\qty{6}{\kilo\meter}\times\qty{5}{\kilo\meter}$
* Ces cases sont appelées subsquares
* Les niveaux supérieurs sont les squares et les fields
</left>
<right>
[photo:4:n_locator_welt:Locator Maidenhead à l'échelle mondiale. Données cartographiques © Contributeurs OpenStreetMap, SRTM. Représentation cartographique © OpenTopoMap (CC-BY-SA)]
</right>

<note>
* nommé d'après la *ville de Maidenhead*, située à l'ouest de Londres au Royaume-Uni.
* C'est là qu'en 1980 s'est tenue une conférence technique de l'IARU qui a réformé le système de locator QRA utilisé auparavant.
</note>

---
[photo:1010:n_locator_jn:Le field JN du système de locator Maidenhead. Données cartographiques © Contributeurs OpenStreetMap]

<note>
Les squares du field JO sont affichés
</note>

--- style="font-size: 0.7em;"
## Niveaux du locator Maidenhead

| X: Désignation | l: Traduction | l: Désignation alternative | c: | c: ex. |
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
