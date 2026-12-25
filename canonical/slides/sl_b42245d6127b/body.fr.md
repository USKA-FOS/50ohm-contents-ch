--- style="font-size: 0.8em;"

## Correction d'erreurs en avant (FEC)

* Si le récepteur détecte une erreur (par exemple via des bits de contrôle), il peut demander une retransmission  
* Avec la correction d'erreurs en avant, une redondance supplémentaire (par exemple des bits de contrôle supplémentaires) est ajoutée  
* Ainsi, non seulement on détecte qu'une erreur est présente, mais aussi à quelle position $\rightarrow$ le bit erroné peut être corrigé
* En anglais, on parle de Forward Error Correction (FEC)

---

[question:AE413]

---

[question:AE414]

---

## Code de Hamming – Correction d'erreurs en détail

* Le code de Hamming utilise plusieurs bits de parité pour détecter non seulement les erreurs, mais aussi les corriger  
* Objectif : localiser et corriger une erreur sur un seul bit

---

## Les bits de données

<left>
[picture:683:hamming1:Transmission de 11 bits]
</left>
<right>
* Exemple : transmission d'un mot de données de 11 bits  
* Objectif : détection et correction d'erreur pour une erreur sur un bit
</right>

---

## Nommer les positions des bits

<left>
[picture:682:hamming2:Dénomination alphabétique des positions des bits]
</left>
<right>
* Les positions des bits sont nommées alphabétiquement pour identifier les différentes zones
</right>

---

## Réorganisation avec bits de parité

<left>
[picture:684:hamming3:Réorganisation avec bits supplémentaires]
</left>
<right>
* Agencement des bits de données avec des positions de bits supplémentaires pour les bits de parité
</right>

---

## Quatre bits de parité

<left>
[picture:685:hamming4:Quatre bits de parité dans le code de Hamming]
</left>
<right>
* Au lieu d'un seul bit de contrôle, quatre bits de parité ($p_1$–$p_4$) sont utilisés  
* Ceux-ci couvrent différentes zones des bits de données – à la manière d'une grille de mots croisés
</right>

---

## Groupes de contrôle

<left>
[picture:686:hamming5:Attribution des zones de parité]
</left>
<right>
* Chaque bit de parité sécurise une zone spécifique des données
</right>

---

## Calcul des bits de parité

<left>
[picture:687:hamming6:Calcul des bits de parité (parité paire)]
</left>
<right>
* Pour chaque zone, le bit de parité est calculé en utilisant la parité paire  
* Si une erreur sur un seul bit se produit, le bit erroné peut être déterminé et corrigé
</right>

--- style="font-size: 0.8em;"

## Localiser l'erreur

<left>
[picture:687:hamming6_2:Calcul des bits de parité (parité paire)]
</left>
<right>
* En combinant les zones de parité, la position du bit erroné peut être déterminée  
* Exemple : si un bit spécifique (par exemple le bit $k$) est modifié pendant la transmission, tous les contrôles de parité associés échouent – l'erreur se situe donc au bit $k$
</right>

