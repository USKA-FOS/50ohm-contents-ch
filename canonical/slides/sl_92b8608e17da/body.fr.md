## Bruit et bande passante

* La puissance du bruit est proportionnelle à la bande passante du récepteur
* La variation de niveau peut être calculée à partir du rapport des bandes passantes
* Par exemple lors de l’utilisation de différents filtres

<fragment>
$\Delta P_R = \qty{10 \cdot \log_{10}{\left(\frac{B_1}{B_2}\right)}}{\dB}$
</fragment>

---
[question:AB408]
---
[question:AB409]
--- style="font-size: 0.8em;"
#### Méthode de résolution
* donné : $B_1 = \qty{2,5}{\kilo\hertz}$
* donné : $B_2 = \qty{0,5}{\kilo\hertz}$
* recherché : $\Delta P_R$

<fragment>
$\begin{split}\Delta P_R &= \qty{10 \cdot \log_{10}{\left(\frac{B_1}{B_2}\right)}}{\dB}\\ &= \qty{10 \cdot \log_{10}{\left(\frac{\qty{2,5}{\kilo\hertz}}{\qty{0,5}{\kilo\hertz}}\right)}}{\dB}\\ &\approx \qty{7}{\dB}\end{split}$

* La bande passante diminue $\rightarrow$ le niveau de bruit diminue d’environ $\qty{7}{\dB}$
</fragment>