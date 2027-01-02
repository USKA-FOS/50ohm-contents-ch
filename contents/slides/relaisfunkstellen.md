%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, alte Fragen gelöscht, neue Fragen eingefügt 

<left>
[picture:648:n_relaisfunkstellen_aufbau:Schéma d'un relais avec des utilisateurs]
</left>
<right>
* Permet une portée plus grande qu'une liaison directe
* Souvent situés à des endroits exposés, par exemple des sommets de montagnes, des gratte-ciel, des tours (d'église)
* Ou dans des satellites
</right>

<note>
* On ne peut pas émettre à travers la montagne
* Grâce au relais, les deux radioamateurs peuvent établir une liaison
* Plus sur les satellites plus tard
</note>

---

% ARK: Définition du règlement allemand, non valable pour la Suisse (comme commenté sur le site web)
%une station de radioamateur télécommandée (également dans des satellites), qui émet à distance des émissions de radioamateur reçues, des parties de celles-ci ou d'autres signaux injectés ou stockés, et sert à augmenter l'accessibilité des stations de radioamateur

## Relais

* Aussi appelé *repeater* ou station relais
* Émettent régulièrement leur indicatif d’appel, par exemple HB9UF
* Des emplacements exposés augmentent considérablement la portée

---

## Qui peut exploiter un relais ?

* Les relais sont des *stations non surveillées*
* En Suisse, uniquement par des *associations de radioamateurisme*
* Déclaration à l'OFCOM avant la mise en service
* Recommandé : coordination des fréquences par l'USKA

<note>
* Base légale : art. 44 al. 2 OSR et notice sur le radioamateurisme de l'OFCOM, chapitre 1.3
* Déclaration via le portail eGov
* Contact pour la coordination des fréquences : qrg@uska.ch
</note>

---
[question:VN007]
---

## Fonctionnement

* Reçoit sur la fréquence d'entrée le signal d'une station de radioamateurisme
* Le réémet simultanément sur la fréquence de sortie
* Pour que l'émetteur ne gêne pas, les fréquences sont différentes
* Cet écart est appelé *décalage de fréquence* ou simplement *décalage*

---

## Décalages usuels en Suisse

| r: Bande | r: Décalage |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{6}{\meter}$ et $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ ou $\qty{35}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Décalage de fréquence]

---
Exemple du relais $\qty{70}{\centi\meter}$ HB9UF sur le Pilatus :
* Fréquence d'entrée : $\qty{431,200}{\mega\hertz}$
* Décalage : $\qty{-7,600}{\mega\hertz}$
* Fréquence de sortie : $\qty{438,800}{\mega\hertz}$

---
[question:BE401]
---
[question:BE402]
---
[question:BE403]

---

## Fonctionnement crossband
* Émet et reçoit simultanément sur deux bandes différentes, par exemple $\qty{2}{\meter}$ et $\qty{70}{\centi\meter}$
* Conversion du mode d'émission également possible, par exemple SSB en FM

---

## Digipeater
* Transmet des données au lieu de la voix
* Reçoit et émet des paquets de données
* L'émission peut n'être que partielle ou différée
* Les paquets de données peuvent être répétés
* Des champs de données individuels peuvent être modifiés

<note>
* Pour le Packet Radio, populaire dans les années 90 avant Internet
* Sera abordé plus en détail plus tard
</note>

---
[question:NF118]
---

## Réglages particuliers
* D'autres réglages peuvent être nécessaires pour se connecter au relais
* Toutes les informations figurent dans la *liste des relais de l'USKA*
* Outre les relais FM, il en existe pour la voix numérique comme DMR ou D-Star

<note>
Liste des relais : https://uska.ch/de/funkamateure/repeater-liste-und-bandplaene/hb-voice-repeater-list/
</note>

---
[question:NE309]
---
[question:NE308]
---

## Ton d'appel et squelch tonal

* La plupart des relais FM ne s'ouvrent qu'avec le bon ton
* *Sous-ton (CTCSS)* : ton grave pendant toute l'émission, par exemple $\qty{71,9}{\hertz}$ pour HB9UF
* *Ton d'appel* : ton bref de $\qty{1750}{\hertz}$ au début, rare aujourd'hui
* *Squelch tonal (TSQ)* : Le haut-parleur propre ne s'ouvre qu'avec le bon sous-ton

<note>
* Le ton empêche les interférences d'activer le relais
* Si le sous-ton est absent ou incorrect, le relais reste silencieux
* Le squelch tonal ne fonctionne que si le relais émet aussi le sous-ton
</note>

---

## Espacement des canaux

* Wide-FM (FM-W) : pour un espacement des canaux de $\qty{25}{\kilo\hertz}$
* Narrow-FM (FM-N) : pour un espacement des canaux de $\qty{12,5}{\kilo\hertz}$
* Les deux sont répandus en Suisse
* Relais avec $\qty{12,5}{\kilo\hertz}$ : la Wide-FM est trop large, déforme et gêne les fréquences voisines
* Relais avec $\qty{25}{\kilo\hertz}$ : la Narrow-FM a une excursion trop faible et est trop silencieuse

---
[question:BE407]
---
[question:BE417]
---

## Trafic radio via relais
* Transmissions courtes
* pas d'appels CQ, seulement donner son propre indicatif d’appel
* lors de l'appui sur PTT pour tester, toujours donner son indicatif d’appel
* Les stations mobiles et portables ne sont souvent en portée de réception que brièvement
* Pause entre les transmissions pour permettre à d'autres stations de s'annoncer

---
[question:BE406]
---
[question:BE404]
---

## Doublage
* En cas de parole simultanée, l'émission est perturbée jusqu'à l'illisibilité
* Éviter le « doublage » par une passation correcte
* Ne commencer à émettre que lorsque la station précédente a terminé

---
[question:NE310]
---
[question:BE405]

% ARK: Puissance d'émission selon le règlement allemand AFuV supprimée, ne s'applique pas à la Suisse

---

## Rapport

* L'intensité du signal reçu (S) est celle du relais
* Seule la lisibilité (R) est évaluée dans le rapport
* Exemple : « Ton rapport : R = 5 », ainsi également dans le journal et sur la carte QSL

<note>
À l'oral, on peut ajouter : « ... et je reçois le relais avec S = 9. »
</note>

---
[question:BE408]
