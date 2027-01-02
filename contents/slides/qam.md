## Situation de départ : ASK et PSK

* Avec ASK et PSK, on peut utiliser plus de symboles pour transmettre plus de bits par symbole
* Avec un très grand nombre de symboles, les états de signal possibles se rapprochent cependant toujours davantage
* Le récepteur doit ainsi pouvoir détecter des différences plus petites
* Le procédé devient plus sensible aux perturbations

<note>
Il semble d'abord évident d'utiliser simplement toujours plus d'amplitudes ou de positions de phase. Cela permet certes de transmettre plus de bits par symbole, mais en même temps, il devient plus difficile pour le récepteur de distinguer sûrement les symboles individuels les uns des autres.
</note>

---

## Modulation d'amplitude en quadrature (QAM)

* Astuce : on ne modifie pas qu'*un* seul paramètre
* La QAM combine différentes
  * amplitudes et
  * positions de phase
* Un symbole correspond à une combinaison spécifique d'amplitude et de phase

<fragment>
À débit de symboles égal, on peut ainsi transmettre plus de bits par seconde.
</fragment>

<note>
Au lieu de devoir distinguer, par exemple avec l'ASK, un très grand nombre d'amplitudes différentes, la QAM utilise simultanément deux degrés de liberté : l'amplitude et la phase.

Ainsi, avec un nombre relativement restreint de valeurs différentes, on peut déjà générer un plus grand nombre de symboles distincts.
</note>

--- style="font-size: 0.7em;"
## Exemple : 8-QAM

[picture:702:a_8qam:Signal d'un signal 8-QAM, par symbole avec amplitude ($\num{0,5}$ ou $\num{1}$), position de phase et séquence binaire à 3 chiffres]

* $\num{8}$ symboles différents
* Chaque symbole possède une amplitude et une position de phase spécifiques
* $\num{8}$ symboles → $\num{3}$ bits par symbole

<note>
La figure montre un signal 8-QAM dans le domaine temporel.

À chaque symbole est attribuée, par le mapping, une séquence binaire à trois chiffres. Comme il existe huit symboles différents, trois bits peuvent être transmis avec chaque symbole.
</note>

---
## Exemple : 16-QAM

<left>
[picture:1061:a_16qam:Diagramme I/Q pour un mapping 16-QAM]
</left>
<right>
* $\num{16}$ points de signal différents
* Chaque point correspond à une paire de valeurs $(I,Q)$
* Il en résulte différentes amplitudes et positions de phase
* $\num{16}$ symboles → $\num{4}$ bits par symbole
</right>

<note>
Le diagramme de constellation permet de voir particulièrement bien comment la QAM génère de nombreux symboles différents.

Avec la 16-QAM, il y a 16 points de signal possibles. À chaque point est attribuée une combinaison binaire à quatre chiffres.

La position d'un point est décrite par les deux valeurs I et Q. Celles-ci déterminent à leur tour l'amplitude et la position de phase du signal résultant.
</note>

---
[question:AE403]

---
## Comment un signal QAM est-il généré ?

Après avoir découvert le diagramme de constellation, la question se pose :

<fragment>
**Comment un émetteur génère-t-il un point de signal souhaité ?**
</fragment>

<fragment>
Pour cela, on peut utiliser un *modulateur I/Q*.
</fragment>

---
## Modulateur I/Q

<left>
[picture:196:a_iq_modulator:Schéma bloc d'un modulateur I/Q]
</left>
<right>
* Deux porteuses de même fréquence
* Déphasage de $\qty{90}{\degree}$
* Une porteuse est pondérée par le *signal I*
* L'autre porteuse est pondérée par le *signal Q*
* Ensuite, les deux signaux sont additionnés
</right>

<note>
Un modulateur I/Q fonctionne avec deux porteuses sinusoïdales de même fréquence. Les deux porteuses sont déphasées de 90 degrés l'une par rapport à l'autre.

La première est pondérée par la valeur I et la seconde par la valeur Q. Ensuite, les deux composantes du signal sont additionnées.

Selon la combinaison de I et Q, il en résulte un signal avec une amplitude et une position de phase spécifiques.
</note>

---
## I et Q déterminent l'amplitude et la phase

* Chaque point de signal dans le diagramme de constellation correspond à une paire de valeurs $(I,Q)$
* En modifiant I et Q, on modifie
  * l'amplitude et
  * la position de phase
  du signal résultant

<fragment>
Ainsi, le modulateur I/Q peut générer n'importe quel point souhaité du mapping.
</fragment>

<note>
C'est le lien direct entre le diagramme de constellation et le circuit réel :

Les coordonnées d'un point de signal sont exactement les valeurs I et Q avec lesquelles le modulateur I/Q est piloté.

Le diagramme de constellation n'est donc pas seulement une représentation du signal. Il décrit directement quelles valeurs I et Q doivent être générées.
</note>

--- style="font-size: smaller;"

## Essayer la modulation I/Q

[include:applet_iq_169]

<note>
L'applet permet d'expérimenter directement l'effet des deux valeurs I et Q.

Lorsque I et Q sont modifiés, le point de signal se déplace dans le diagramme de constellation. Simultanément, on peut observer comment l'amplitude et la phase du signal résultant changent.

Cela permet également de comprendre comment un modulateur I/Q peut générer les différents points d'un mapping QAM.
</note>

---

[question:AF632]

---

[question:AE404]

---

## I et Q depuis le logiciel

* Un microcontrôleur, un processeur de signal ou un SDR calcule les valeurs pour I et Q
* Pour chaque symbole, la paire de valeurs correspondante $(I,Q)$ est déterminée

<fragment>
Exemple 16-QAM :

* $\num{4}$ valeurs I possibles
* $\num{4}$ valeurs Q possibles
* $\num{4}\cdot\num{4}=\num{16}$ points de signal possibles
</fragment>

<note>
Les valeurs I et Q ne doivent pas être générées par un circuit analogique compliqué.

Dans un système numérique, le logiciel peut simplement déterminer, pour chaque symbole à transmettre, les deux valeurs numériques associées.

Avec une 16-QAM, on peut par exemple utiliser respectivement quatre valeurs différentes pour I et Q. Les combinaisons donnent au total 16 points de signal.
</note>

---

## De la valeur numérique au signal I/Q

* I et Q sont d'abord disponibles sous forme de *valeurs numériques*
* Des convertisseurs numérique-analogique en font des signaux analogiques I et Q
* Ces signaux pilotent le modulateur I/Q

<fragment>
Le mapping souhaité peut ainsi être défini en grande partie dans le *logiciel*.
</fragment>

<note>
Le logiciel génère d'abord des valeurs numériques pour I et Q.

Des convertisseurs numérique-analogique les transforment ensuite en tensions analogiques qui peuvent être appliquées au modulateur I/Q.

En simplifiant, le logiciel doit donc seulement calculer quel point du diagramme de constellation doit être généré.
</note>

---

## Radio logicielle (SDR)

* Dans une *radio logicielle (SDR)*, une grande partie du traitement du signal est exécutée en logiciel
* Le logiciel calcule les signaux I et Q nécessaires
* Le matériel radiofréquence peut rester le même pour de nombreux procédés de modulation différents

<fragment>
Le procédé de modulation est ainsi déterminé en grande partie par le *logiciel*.
</fragment>

---

## Pas seulement la modulation numérique

Un modulateur I/Q peut aussi traiter des signaux I et Q continûment variables.

<fragment>
On peut ainsi générer par exemple :

* AM
* FM
* PM
* BLU
* PSK
* QAM
</fragment>

<note>
Le principe I/Q n'est nullement limité à la QAM ou à d'autres procédés de modulation numérique.

Le logiciel peut, au lieu de valeurs de symbole fixes individuelles, générer aussi des évolutions continûment variables pour I et Q.

Avec l'AM, par exemple, c'est principalement la valeur absolue du vecteur signal qui est modifiée. Avec la PM, c'est son angle qui est modifié.

La FM peut aussi être générée via la phase : la phase est modifiée continuellement, la vitesse du changement de phase correspondant à la fréquence instantanée.

Avec des signaux I et Q appropriés, on peut également générer un signal à bande latérale unique.
</note>

---

## Modulateur I/Q universel

* Le même modulateur I/Q peut générer de nombreux procédés de modulation différents
* Seules les évolutions de *I* et *Q* doivent être calculées différemment
* Le matériel RF peut rester largement inchangé

<fragment>
Le modulateur I/Q est ainsi en quelque sorte le  
**« couteau suisse des modulateurs »**.
</fragment>

<note>
C'est précisément cette propriété qui rend la technologie SDR moderne si flexible.

Au lieu de nécessiter un circuit modulateur distinct pour l'AM, la FM, la BLU, la PSK ou la QAM, on peut utiliser le même matériel I/Q de base.

Le procédé souhaité est obtenu parce que le logiciel calcule d'autres signaux I et Q.
</note>
