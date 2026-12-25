## Détection d'erreurs : Bit de parité

* Un bit de contrôle supplémentaire (bit de parité) est ajouté aux données  
* Deux variantes :  
  * *Parité paire* : Le nombre de uns est fixé à un nombre pair  
  * *Parité impaire* : Le nombre de uns est fixé à un nombre impair  
* L'émetteur et le récepteur doivent s'accorder sur la méthode utilisée

---

## Parité paire : Exemple 1

<left>
[picture:677:byte:Un octet]
</left>
<right>
* Octet à transmettre  
* On compte 5 uns → nombre impair  
* Le bit de parité doit être mis à $\num{1}$ pour obtenir un nombre pair
</right>

---

## Parité paire : Bit de parité défini

<left>
[picture:678:even_parity:L'octet avec le bit de parité paire]
</left>
<right>
* Le bit de parité a été mis à $\num{1}$  
* Le mot de données avec le bit de parité a un nombre pair de uns
* En cas d'erreur de transmission, le bit de parité ne correspond plus
</right>

---

## Parité paire : Exemple 2

<left>
[picture:679:even_parity_2:Octet avec parité paire]
</left>
<right>
* Octet original : 4 uns (pair)  
* Le bit de parité est mis à $\num{0}$
</right>

---
## Détection d'erreurs pour les erreurs de bit

* Avec une erreur d'un bit, la parité est inversée → erreur détectée  
* Avec deux erreurs, la parité reste la même → erreur non détectée  
* Avec trois erreurs, la parité change à nouveau → erreur détectée

---

[question:AE411]

---

[question:AE412]

---

## Détection d'erreurs étendue

* Des bits de contrôle supplémentaires peuvent détecter des erreurs multi-bits  
* Pour les messages de longueur variable, des méthodes de somme de contrôle comme la *vérification de redondance cyclique (CRC)* sont souvent utilisées  
* La CRC détecte les erreurs jusqu'à une certaine probabilité résiduelle

<note>
Des procédures similaires de chiffre de contrôle sont utilisées pour l'IBAN ou les numéros de pièces d'identité.
</note>

---

[question:AE410]
