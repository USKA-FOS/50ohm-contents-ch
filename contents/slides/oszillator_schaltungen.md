### Oscillateurs

* L'un des circuits les plus importants en radioamateurisme
* Génération d'oscillations haute fréquence dans les émetteurs et récepteurs
* Cœur de chaque appareil radio

---
### Gain de boucle

* Élément amplificateur dont le signal de sortie est réinjecté sur l'entrée
* En phase
* Amplitude au moins égale $\rightarrow$ gain de boucle supérieur à $1$
* Nécessaire pour l'auto-excitation et maintient l'oscillation

---
[question:AD613]
---
<left>
[picture:760:a_oszillator_schaltungen_oszillator:Circuit d'un oscillateur à trois points à couplage capacitif]
</left>
<right>
* Le signal de sortie est réinjecté de l'émetteur vers la base via un diviseur de tension capacitif
* La fréquence est déterminée par le circuit oscillant dans la base et le diviseur de tension capacitif connecté en parallèle
* Oscillateur en montage à collecteur commun
</right>
<note>
* Les circuits à transistor seront abordés un peu plus tard dans le chapitre
* Oscillateur à trois points : le transistor est connecté à trois points du diviseur de tension capacitif – en haut la base, au milieu l'émetteur, en bas le collecteur (en alternatif via la masse)
</note>

---
[question:AD614]
---
[question:AD616]
---
<left>
[picture:497:a_oszillator_schaltungen_quarzoszillator:Circuit d'un oscillateur à quartz en montage à collecteur commun avec le quartz fonctionnant à la fréquence fondamentale]
</left>
<right>
* Le circuit oscillant est remplacé par un quartz
* Le quartz peut osciller à la fréquence fondamentale ou sur des harmoniques (harmoniques supérieures) $\rightarrow$ l'amplificateur doit être sélectif en fréquence, par exemple conçu avec un circuit oscillant pour cela
</right>
<note>
Il n'y a pas d'autre circuit oscillant ici, donc le quartz fonctionne à la fréquence fondamentale
</note>

---
[question:AD617]
---
### Découplage du signal

* Toujours au point de plus basse impédance d'un oscillateur
* Ainsi, l'oscillateur est peu chargé
* En montage à collecteur commun, à l'émetteur du transistor

---
### Étage tampon

* Ajouter un étage tampon après
* Découple l'oscillateur des autres parties du circuit
* La fréquence n'est pas influencée par la charge de la sortie
* L'étage tampon est souvent un montage à collecteur commun (en émetteur suiveur) et a une haute impédance d'entrée

---
[question:AD610]
---
[question:AD615]
---
### Mesure

* Une mesure doit être effectuée après l'étage tampon
* Sinon, l'oscillateur est chargé par les capacités parasites
* La fréquence en est influencée

---
[question:AD619]
---
[question:AD618]
