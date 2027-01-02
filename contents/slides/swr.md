%ARK: Helvétisation de base effectuée, questions vérifiées

* Les antennes ont une impédance d’alimentation ou de point d’alimentation, dépendant de la disposition précise des éléments de l’antenne
* Si celle-ci ne correspond pas à l’impédance caractéristique du câble d’alimentation, une *réflexion* se produit
* La puissance d’émission est réfléchie vers l’appareil radio $\rightarrow$ ne peut pas être rayonnée par l’antenne
* Si l’impédance d’alimentation de l’antenne et l’impédance caractéristique de la ligne d’alimentation correspondent, il y a *adaptation*

---

## Rapport d’ondes stationnaires (ROS)

* Valeur de mesure pour la qualité de l’adaptation de l’antenne
* Indique de manière simplifiée la quantité de puissance d’émission réfléchie par l’antenne
* Abréviation ROS de l’anglais « standing wave ratio »
* Mesuré avec un *ROS-mètre*, en abrégé *ROS-mètre*

<note>
Calcul précis : $\text{ROS} = \frac {\sqrt{P_\text{V}}+\sqrt{P_\text{R}}} { \sqrt{P_\text{V}}-\sqrt{P_\text{R}}}$ avec $P_\text{V}$ puissance incidente et $P_\text{R}$ puissance réfléchie
</note>

---

## ROS-mètre

Mesure simultanément la puissance d’émission vers l’antenne et la puissance réfléchie, réfléchie

<left>
[photo:144:swr_meter:Un ROS-mètre simple pour déterminer le rapport d’ondes stationnaires]
</left>
<right>
[photo:143:swr_meter_kreuzzeiger:ROS-mètre à double aiguille, aiguille gauche pour la puissance incidente et aiguille droite pour la puissance réfléchie ; pour lire le ROS, suivre la ligne verte au point d’intersection des deux aiguilles vers le bas]
</right>
---
Est inséré entre l’émetteur-récepteur et l’antenne ou est déjà intégré dans l’émetteur-récepteur

<left>
[picture:670:n_trx_kabel_swr_antenne:Schéma de principe d’un ROS-mètre entre l’émetteur-récepteur et l’antenne]
</left>
<right>
[photo:1011:n_swr_display:Affichage d’un émetteur-récepteur, échelle ROS encadrée en orange]
</right>
<note>
ROS-mètre et S-mètre sonnent similaires, mais sont différents : le ROS-mètre mesure le rapport d’ondes stationnaires à l’émission, le S-mètre mesure l’intensité du signal à la réception
</note>

---
[question:NI201]

---

[question:NF101]

---
[question:NI202]

---
## Bonne adaptation

* En cas d’adaptation parfaite, la valeur $\num{1}$ est affichée
* La meilleure valeur réalisable
* Toute la puissance est absorbée par l’antenne
* Aucune puissance n’est réfléchie vers l’émetteur

---
[question:NG301]

---
[question:NI203]

---
## Mauvaise adaptation

* En cas de mauvaise adaptation, une valeur proche de l’infini ($\infty$) est affichée
* Aucune antenne connectée, ligne de transmission interrompue ou court-circuitée
* Mauvaise adaptation de l’antenne ou ligne de transmission endommagée
* Peut dans le pire des cas détruire l’émetteur

---

* Avec un ROS de $\num{2}$, $\qty{11}{\percent}$ de la puissance d’émission sont réfléchis
* Avec un ROS de $\num{3}$, $\qty{25}{\percent}$ de la puissance d’émission sont réfléchis
* Les émetteurs-récepteurs modernes réduisent automatiquement la puissance d’émission pour protéger l’émetteur

---
[question:NG302]

---

[question:NG303]

---
## Forte atténuation du câble

* Réduit le signal réfléchi
* Conduit à une fausse mesure
* Par exemple avec un câble long
* Le signal est atténué à l’aller et au retour

---
[question:NG208]

<note>
* Le ROS semble meilleur, mais seule la puissance réfléchie est atténuée
</note>
