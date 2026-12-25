%ARK: Grundhelvetisierung durchgeführt, Fragen abgeglichen, alte Fragen gelöscht, neue Fragen eingefügt 

<left>
[picture:648:n_relaisfunkstellen_aufbau:Schéma d'un relais avec des utilisateurs]
</left>
<right>
* Permet une portée plus grande qu'en liaison directe
* Souvent situés dans des endroits exposés, par exemple sommets de montagnes, gratte-ciels, tours (d'église)
* Ou dans des satellites
</right>

<note>
* On ne peut pas passer à travers la montagne
* Grâce au *relais*, les deux radioamateurs peuvent établir une liaison
* Plus sur les satellites plus tard
</note>

---

## Définition d'un relais
une station de *radioamateurisme* télécommandée (également dans des satellites), qui émet à distance des *émissions* de *radioamateurisme* reçues, des parties de celles-ci ou d'autres *signaux* injectés ou stockés, et sert ainsi à *augmenter* l'accessibilité des stations de *radioamateurisme*

---
<left>
* Aussi appelé brièvement : *relais* ou répéteur
* Émettent régulièrement leur *indicatif d’appel*
</left>
<fragment>
<right>
* Les *relais* ne sont pas exploités avec des *indicatifs d’appel* personnels.
* Les *relais* ne sont généralement pas occupés en permanence.
* Les *relais* ne doivent pas nécessairement être exploités dans des endroits géographiquement exposés.
* Les endroits géographiquement exposés augmentent considérablement la portée
</right>
</fragment>

---
[question:VN007]
---

## Fonctionnement
<left>
* Reçoit sur la fréquence d'entrée le *signal* d'une station de *radioamateurisme*
* Le réémet simultanément sur la fréquence de sortie
* Pour que l'*émetteur* ne perturbe pas, les fréquences sont différentes
</left>
<right>
<fragment>
L'écart est appelé *décalage de fréquence* ou simplement *décalage*

| r: *Bande* | r: Décalage |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Décalage de fréquence]
</fragment>
</right>

---
Exemple d'un *relais* $\qty{70}{\centi\meter}$ :
* Fréquence d'entrée : $\qty{431,275}{\mega\hertz}$
* Décalage : $\qty{-7,600}{\mega\hertz}$
* Fréquence de sortie : $\qty{438,875}{\mega\hertz}$

---
[question:BE401]
---
[question:BE402]
---
[question:BE403]

---

## Fonctionnement crossband
* Émet et reçoit simultanément sur deux *bandes* différentes, par exemple $\qty{10}{\meter}$ et $\qty{70}{\centi\meter}$
* Conversion du mode d'*émission* également possible, par exemple SSB en FM

---

## Digipeater
* Transmet des données au lieu de la parole
* Reçoit et émet des *paquets de données*
* L'*émission* peut n'avoir lieu qu'en partie ou avec un décalage temporel
* Les *paquets de données* peuvent être répétés
* Des champs de données individuels peuvent être modifiés

<note>
* Pour Packet Radio, qui était populaire dans les années 90 avant Internet
* Sera abordé un peu plus en détail plus tard
</note>

---
[question:NF118]
---

## Réglages particuliers
* Si nécessaire, des réglages supplémentaires (par exemple sous-ton avec CTCSS) sont requis pour la connexion au *relais*
* Ces informations sont disponibles dans les répertoires de *relais*, sur des sites web ou auprès du responsable du *relais*
* Outre les *relais* FM, il en existe pour la voix numérique comme DMR ou D-Star

<note>
Un exemple de réglage supplémentaire est un sous-ton avec CTCSS
</note>

---
[question:NE309]
---
[question:NE308]
---

## Largeur de bande de canal
* L'espace requis dans le spectre des fréquences
* Wide-FM : $\qty{25}{\kilo\hertz}$
* Narrow-FM : $\qty{12,5}{\kilo\hertz}$
* Les *relais* préfèrent le Narrow-FM, car sinon les *signaux* sont déformés et les fréquences voisines sont perturbées

---
[question:BE407]
---

## Fonctionnement sans perturbation
* En principe, tous les radioamateurs peuvent utiliser les *relais* avec leur *indicatif d’appel* attribué
%* L'exploitant peut exclure des radioamateurs pour garantir un fonctionnement sans perturbation
%* L'*OFCOM* doit en être informé

---
[question:BE417]
---

## Trafic radio via un *relais*
* Brèves transmissions
* pas d'appels CQ, seulement donner son propre *indicatif d’appel*
* lors de l'appui sur la touche d'émission pour tester, toujours donner son propre *indicatif d’appel*
* Les stations mobiles et portables ne sont souvent que temporairement à portée de réception
* Pause entre les transmissions pour permettre à d'autres stations de s'annoncer

---
[question:BE406]
---
[question:BE404]
---

## Doublage
* En cas de parole simultanée, l'*émission* est perturbée jusqu'à devenir illisible
* Éviter le « doublage » par une transmission correcte
* Ne commencer l'*émission* que lorsque la station précédente a terminé

---
[question:NE310]
---
[question:BE405]

%## *Puissance d'émission*
%* Selon l'annexe 1 de l'AFuV
%* Pour une station automatique au-dessus de $\qty{30}{\mega\hertz}$ avec $\qty{50}{\watt}$ ERP

---
[question:BE408]
---

## Rapport
* L'*intensité du signal* (S) reçue est celle du *relais*
* On y renonce
* Seule la lisibilité (R) est évaluée dans le rapport
* Il n'est pas d'usage de confirmer les QSO via un *relais* par une QSL
