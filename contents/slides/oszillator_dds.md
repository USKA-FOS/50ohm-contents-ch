### DDS

[picture:1082:a_oszillator_dds:Schéma bloc d'une synthèse numérique directe (DDS)]

* Génération de signaux périodiques, à bande limitée, avec une haute résolution fréquentielle
* État de l'art pour la génération de signaux
* La fréquence est réglable très finement
* La FM et la PM peuvent être générées directement

--- style="font-size: smaller;"
[picture:1082:a_oszillator_dds:Schéma bloc d'une synthèse numérique directe (DDS)]

* Un générateur d'horloge à fréquence fixe fait incrémenter un compteur d'adresses
* En cas de débordement, le compteur d'adresses recommence depuis le début
* Une table de sinus (lookup table) fournit une valeur sinusoïdale numérique prédéfinie
* Cette valeur est convertie en un signal analogique via un registre dans un convertisseur numérique/analogique

<note>
Le principe de fonctionnement n'est pas pertinent pour l'examen, seul le schéma bloc doit être reconnu
</note>

---
[question:AD620]