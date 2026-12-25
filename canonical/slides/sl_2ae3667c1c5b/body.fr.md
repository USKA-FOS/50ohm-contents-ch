## Tâche

* Le contrôle automatique de gain (Automatic Gain Control, *AGC*) règle le signal de sortie BF en fonction du signal d'entrée HF fluctuant
* Utilisation par exemple lors du fading
* Les variations de volume sonore sont réduites

---
## Fonctionnement

* Détection du niveau de réception à la sortie de la branche réceptrice
* Cela permet de régler le gain HF
* Influence du volume de réception après la démodulation
* Adaptation du comportement de réponse (temps d'attaque, temps de déclin) possible

<note>
* Ne pas confondre avec le contrôle automatique de niveau (Automatic Level Control, ALC) dans l'émetteur
</note>

---
## Modes AGC

<left>
* AGC Lent
* AGC Normal
* AGC Rapide
* AGC Désactivé
</left>
<right>
* BLU : AGC Lent ou Normal
* Morse : AGC Normal ou Rapide
* Modes numériques : AGC Rapide ou Désactivé
</right>
<note>
* Comportement de réponse rapide en CW, afin que les signaux forts ne puissent pas masquer les signaux faibles et que la régulation suive rapidement
</note>

---
[question:EF211]
---
[question:EF212]