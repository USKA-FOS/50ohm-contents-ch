--- style="font-size: 0.8em;"

## Loi de Shannon-Hartley

* Le débit de transmission de données réalisable dépend de la bande passante utilisable et du rapport signal / bruit.
* À partir de ces deux grandeurs, la loi de Shannon-Hartley permet de calculer le débit de transmission de données théoriquement maximal pour un canal de transmission :

$C=B \cdot \log_2 \left(1+{\dfrac{P_\text{S}}{P_\text{N}}}\right) \unit{\bit\per\second}$

---

## Aide-mémoire : SNR de 0 dB

* Une valeur facile à retenir s'obtient pour un rapport signal / bruit de $\qty{0}{\dB}$.
* Ici, la bande passante en hertz correspond exactement au débit de données maximal atteignable en $\unit{\bit\per\second}$.

---
[question:AE416]

---

## Estimer plutôt que calculer

* Des rapports signal / bruit plus faibles permettent des débits de données proportionnellement plus faibles, des rapports signal / bruit meilleurs permettent des débits plus élevés.
* Les calculs étant assez complexes, les questions d'examen sont conçues de manière à pouvoir estimer facilement le résultat.

---
[question:AE417]
---
#### Méthode de résolution

Pour un SNR de $\qty{0}{\dB}$, la bande passante en $\unit{\hertz}$ correspond exactement au débit de données maximal atteignable en $\unit{\bit\per\second}$, soit $\qty{2,7}{\kilo\bit\per\second}$.

---
[question:AE418]
---
#### Méthode de résolution

Pour un SNR de $\qty{0}{\dB}$, la bande passante en $\unit{\hertz}$ correspond exactement au débit de données maximal atteignable en $\unit{\bit\per\second}$, soit $\qty{10}{\mega\bit\per\second}$.

---
[question:AE420]
---
#### Méthode de résolution

Pour un SNR de $\qty{-20}{\dB}$, le débit de données maximal atteignable doit être inférieur à $\qty{2,7}{\kilo\bit\per\second}$. Seule la réponse $\qty{39}{\bit\per\second}$ peut être correcte.

---
[question:AE419]
---

#### Méthode de résolution

Pour un SNR de $\qty{30}{\dB}$, le débit de données maximal atteignable doit être supérieur à $\qty{10}{\mega\bit\per\second}$. Seule la réponse $\qty{100}{\mega\bit\per\second}$ peut être correcte.

