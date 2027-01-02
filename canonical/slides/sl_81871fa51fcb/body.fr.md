---

### Symbole
* Un *symbole* est un état de signal distinct.
* Les symboles peuvent différer par exemple par l'*amplitude*, la *fréquence* ou la *phase*.
* Plus de symboles possibles permettent plus de *bits par symbole*.

---

### Débit de symboles
* Le *débit de symboles* indique le nombre de symboles transmis par *seconde*, l'unité du débit de symboles est le *baud*.
* Le *débit de transmission de données* et le débit de symboles ne sont donc pas toujours identiques.
* Si seulement deux symboles sont utilisés et chaque *bit* est envoyé individuellement, le débit de symboles en baud correspond au débit de données en $\unit{\bit\per\second}$.
* Cependant, si plus de symboles sont utilisés et plusieurs bits sont transmis simultanément, le débit de données est supérieur au débit de symboles.

---

**Exemples**

* 2 symboles → 1 bit/symbole
* 4 symboles → 2 bits/symbole
* 8 symboles → 3 bits/symbole

---

* La formule $R_\mathrm{D} = R_\mathrm{S} \cdot N$ représente la relation :

<fragment>
* $R_\mathrm{D}$ → *débit de transmission de données* en $\unit{\bit\per\second}$
* $R_\mathrm{S}$ → *débit de symboles* en $\unit{\baud}$
* $N$ → taille du symbole en $\unit{\bit\per\text{Symbol}}$
</fragment>

---

[question:AA104]

---

Exemples :

<fragment>
*RTTY* : commutation entre deux fréquences de symbole, de sorte qu'un bit ($\num{0}$ ou $\num{1}$) peut être transmis par symbole.
→ débit de données = débit de symboles
</fragment>

<fragment>
*FT4* : commutation entre quatre fréquences de symbole, de sorte que deux bits ($\num{00}$, $\num{01}$, $\num{10}$ ou $\num{11}$) peuvent être transmis par symbole.
→ débit de données = 2 $\cdot$ débit de symboles
</fragment>

---

[question:AE405]

---

#### Méthode de résolution
* donné : $R_S = \qty{45,45}{\baud}$
* donné : $N=\qty{1}{\bit\per\text{Symbol}}$
* recherché : $R_\mathrm{D}$

<fragment>
$\begin{split} R_\mathrm{D} &= R_\mathrm{S} \cdot N\\ &= \qty{45,45}{\baud} \cdot \qty{1}{\bit\per\text{Symbol}} = \qty{45,45}{\bit\per\second} \end{split}$
</fragment>

---

[question:AE406]

---

#### Méthode de résolution
* donné : $R_S = \qty{23,4}{\baud}$
* donné : $N=\qty{2}{\bit\per\text{Symbol}}$
* recherché : $R_\mathrm{D}$

<fragment>
$\begin{split} R_\mathrm{D} &= R_\mathrm{S} \cdot N\\ &= \qty{23,4}{\baud} \cdot \qty{2}{\bit\per\text{Symbol}} = \qty{46,8}{\bit\per\second} \end{split}$
</fragment>