## Démodulation des signaux

* La démodulation convertit un signal HF modulé en un signal BF audible  
* Selon la modulation utilisée, une méthode de démodulation appropriée est choisie  
* Objectif : restauration du signal BF d'origine

---
### Démodulation AM

<left>
[picture:141:demodulator_huellkurvendemodulator_am:Détecteur d'enveloppe pour la démodulation des signaux AM]
</left>
<right>
* Les signaux AM sont traités avec un détecteur d'enveloppe  
* Le signal HF est sélectionné par un circuit oscillant et redressé  
* Le condensateur se charge $\rightarrow$ la résistance se décharge avec une constante de temps définie
</right>

---

[question:AD501]

--- style="font-size: 0.7em;"
### Signal au point X

<left>
[picture:607:demodulator_huellkurvendemodulator_am_2:Détecteur d'enveloppe avec signal d'entrée FI]

[picture:146:demodulator_huellkurvendemodulator_am_abbx:Signal démodulé au point X]
</left>
<right>
* Connexion X : tension de crête redressée  
* Légère chute de tension due à la décharge parallèle  
* L'enveloppe correspond au signal BF modulé, superposé à un signal en dents de scie  
* Le filtrage ultérieur élimine la composante porteuse
</right>

---

[question:AD502]

--- style="font-size: 0.75em;"
### Démodulation FM

<left>
[picture:841:demodulator_flankendiskriminator:Circuit oscillant en tant que discriminateur de pente]

[picture:149:demodulator_flankendiskriminator_schaltung:Discriminateur de pente pour FM]
</left>
<right>
* Démodulation FM par discriminateur de pente  
* Le signal de la fréquence intermédiaire passe dans un circuit oscillant  
* Circuit oscillant : fréquence de résonance $f_\text{res}$ légèrement décalée par rapport à $f_\text{FI}$
* Les variations de fréquence sont converties en variations d'amplitude  
* Un démodulateur AM en aval fournit le signal BF
</right>

---

[question:AD504]

---

### Démodulation FM par PLL  

<left>
[picture:77:a_fm_demodulation_pll:Schéma bloc d'une démodulation FM par PLL]
</left>
<right>
* La PLL utilise un oscillateur commandé en tension (VCO) qui suit le signal d'entrée  
* La tension de commande correspond au signal BF modulé
* Prélèvement du signal pour un traitement BF ultérieur
</right>

---

[question:AD505]

---
### Démodulation BLU

* Démodulation BLU par détecteur de produit  
* Un mélangeur en anneau mélange la fréquence intermédiaire (FI) avec un oscillateur de battement (BFO)  
* L'un des produits de mélange est le signal BF souhaité  
* Le BFO doit être exactement accordé sur la porteuse supprimée

---

[question:AD506]

