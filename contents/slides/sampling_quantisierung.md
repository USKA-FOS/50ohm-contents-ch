## Échantillonnage et quantification

Lors de la numérisation d'un signal analogique, deux propriétés doivent être considérées :

* **Quand** le signal est-il mesuré ?
  * Échantillonnage
  * À temps continu → à temps discret
* **Avec quelle précision** la valeur mesurée est-elle représentée ?
  * Quantification
  * À valeurs continues → à valeurs discrètes

<note>
L'échantillonnage et la quantification sont deux étapes distinctes.

Lors de l'échantillonnage, l'axe du temps est discrétisé : on ne considère plus le signal qu'à des instants d'échantillonnage spécifiques.

Lors de la quantification, en revanche, l'axe des valeurs est discrétisé : une valeur mesurée est assignée à l'un d'un nombre fini de paliers possibles.
</note>

---

## Signal analogique

[picture:408:a_wertkont_zeitkont:Signal à valeurs continues et à temps continu]

* À tout instant, une valeur de signal est présente
* La valeur du signal peut prendre n'importe quelle valeur intermédiaire
* Un signal analogique idéal est donc *à temps continu* et *à valeurs continues*

--- style="font-size: smaller;"

## Échantillonnage

<left>
[picture:408:a_wertkont_zeitkont:Signal à valeurs continues et à temps continu]
</left>
<right>
[picture:409:a_wertkont_zeitdisk:Signal à valeurs continues et à temps discret]
</right>

<fragment>
* Le signal n'est échantillonné qu'à des instants spécifiques
* Les valeurs d'échantillonnage individuelles sont appelées *échantillons* (samples)
* D'un signal à temps continu, on obtient un signal *à temps discret*
* Les valeurs elles-mêmes peuvent initialement encore prendre n'importe quelle valeur
</fragment>

<note>
Dans l'échantillonnage idéalisé, seul l'axe du temps est modifié dans un premier temps.

Avant l'échantillonnage, le signal est défini à chaque instant. Après, seules des valeurs à des instants d'échantillonnage spécifiques sont disponibles.

Les valeurs individuelles des échantillons ne doivent pas encore être quantifiées à ce stade. C'est pourquoi le signal à droite est à temps discret, mais encore à valeurs continues.
</note>

---

[question:AF601]

---

[question:AF603]

---

## Échantillonnage

* Le processus d'échantillonnage temporel est appelé *échantillonnage* (sampling)
* Les valeurs d'échantillonnage individuelles sont appelées *échantillons* (samples)
* Entre deux échantillons, le signal analogique peut continuer à évoluer

<fragment>
L'échantillonnage signifie donc :

**à temps continu → à temps discret**
</fragment>

---

[question:AF606]

---

## Fréquence d'échantillonnage

* La *fréquence d'échantillonnage* ou *taux d'échantillonnage* indique combien d'échantillons sont prélevés par unité de temps
* Unité : échantillons par seconde

<fragment>
Exemple du CD audio :

$\num{44100}$ échantillons par seconde

correspondent à

$\qty{44,1}{\kilo\sps}$
</fragment>

<note>
Plus la fréquence d'échantillonnage est élevée, plus l'intervalle de temps entre deux échantillons consécutifs est petit.

La fréquence d'échantillonnage minimale requise sera abordée ensuite avec le théorème d'échantillonnage.
</note>

---

[question:AF615]

---

## Quantification

* Les valeurs d'un signal analogique peuvent prendre n'importe quelle valeur intermédiaire : *à valeurs continues*
* En numérique, seul un nombre fini de valeurs possibles est disponible : *à valeurs discrètes*
* Une valeur mesurée doit être assignée à l'un des paliers disponibles

<fragment>
Ce processus est appelé *quantification*.
</fragment>

<note>
Après l'échantillonnage, nous savons à quels instants nous observons le signal.

Il nous faut maintenant décider avec quelle valeur numérique représenter chaque valeur analogique mesurée.

Si la valeur réelle se situe entre deux paliers possibles, elle est assignée à un palier approprié.
</note>

--- style="font-size: smaller;"

## À valeurs continues et à valeurs discrètes

<left>
[picture:410:a_wertdisk_zeitkont:Signal à valeurs discrètes et à temps continu]
</left>
<right>
[picture:411:a_wertdisk_zeitdisk:Signal à valeurs et à temps discrets]
</right>

* À gauche : les valeurs sont déjà discrètes, le temps est encore continu
* À droite : les valeurs et le temps sont discrets

<fragment>
La combinaison de **l'échantillonnage et de la quantification** produit la représentation numérique d'un signal analogique.
</fragment>

<note>
La représentation de gauche sert principalement à montrer que la discrétisation temporelle et la discrétisation des valeurs sont deux propriétés indépendantes.

Pour la numérisation, la représentation de droite est particulièrement importante : après échantillonnage et quantification, il ne reste que des échantillons individuels, qui ne peuvent en plus prendre qu'un nombre fini de valeurs possibles.
</note>

---

[question:AF602]

---

[question:AF604]

---

[question:AF605]

---

## Exemple pratique : variateur vs. interrupteur à gradins

* Un variateur analogique permet des réglages fins et continus de la luminosité
* Un interrupteur à gradins (par exemple $\num{5}$ positions) n'offre que des niveaux de luminosité fixes – les positions intermédiaires ne sont pas possibles
* Quantification : sélection du palier le plus proche pour représenter la valeur analogique

---
## Résumé

<left>
[include:quantisierung_und_sampling]
</left>
<right>
* L'échantillonnage détermine **quand** une valeur est considérée
* La quantification détermine **quelle valeur numérique** en résulte
* Ce n'est que les deux étapes combinées qui produisent un signal à temps et à valeurs discrets
</right>

<note>
L'applet permet d'observer simultanément l'échantillonnage et la quantification.

La fréquence d'échantillonnage influence l'intervalle de temps entre les échantillons. La quantification détermine, quant à elle, quelles valeurs possibles les échantillons peuvent prendre.

Ainsi, on peut retracer ensemble ces deux étapes initialement indépendantes.
</note>