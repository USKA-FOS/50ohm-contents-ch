## Transformée de Fourier et décomposition des signaux

* Les signaux peuvent être représentés à la fois dans le domaine temporel et dans le domaine fréquentiel  
* Dans le domaine temporel : axe X $\rightarrow$ temps, axe Y $\rightarrow$ tension ou puissance  
* Dans le domaine fréquentiel : axe X $\rightarrow$ fréquence, axe Y $\rightarrow$ amplitude ou puissance

---

## Décomposition des signaux

* Tout signal périodique peut être représenté comme une superposition d’oscillations sinusoïdales  
* Chaque oscillation sinusoïdale a une fréquence, une amplitude et une phase déterminées  
* Ce principe permet de décomposer des signaux complexes en leurs composantes

---

## Transformée de Fourier

* Procédé mathématique complexe qui analyse un signal temporel  
* Montre quelles oscillations sinusoïdales (fréquences) sont contenues dans le signal  
* Le résultat est représenté sous forme de spectre fréquentiel (axe X : fréquence, axe Y : amplitude/puissance)

---

## Transformée de Fourier rapide (FFT)

* Calcul efficace de la transformée de Fourier discrète (DFT)  
* Réduit considérablement la charge de calcul  
* Très répandue dans les logiciels et matériels de traitement du signal

--- style="font-size: smaller;"

## Spectres de formes de signaux typiques

* *Sinus* : une seule fréquence : $f$
* *Carré* : uniquement des multiples impairs : $f$, $3f$, $5f$, $7f$, ...
* *Dent de scie* : tous les multiples entiers : $f$, $2f$, $3f$, $4f$, ...
* *Triangulaire* : uniquement des multiples impairs : $f$, $3f$, $5f$, $7f$, ... (les harmoniques supérieures décroissent plus vite que pour le signal carré)

À l’examen, il faut seulement savoir distinguer le sinus du signal carré. 

<note>
Le signal carré et le signal triangulaire contiennent tous deux uniquement des harmoniques impaires. La différence réside dans la décroissance des amplitudes : pour le signal triangulaire, les harmoniques supérieures deviennent nettement plus petites plus rapidement.
</note>

---

[question:AF630]

---

[question:AB404]

---

[question:AB405]

---

[question:AB406]

---

[question:AB407]
