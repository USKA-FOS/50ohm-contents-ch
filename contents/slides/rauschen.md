## Rauschen und Bandbreite

* Rauschleistung ist proportional zur Bandbreite des Empfängers
* Pegeländerung aus dem Verhältnis der Bandbreiten berechenbar
* z.B. bei Verwendung verschiedener Filter

<fragment>
$\Delta P_R = \qty{10 \cdot \log_{10}{\left(\frac{B_1}{B_2}\right)}}{\dB}$
</fragment>

---
[question:AB408]
---
[question:AB409]
--- style="font-size: 0.8em;"
#### Lösungsweg
* gegeben: $B_1 = \qty{2,5}{\kilo\hertz}$
* gegeben: $B_2 = \qty{0,5}{\kilo\hertz}$
* gesucht: $\Delta P_R$

<fragment>
$\begin{split}\Delta P_R &= \qty{10 \cdot \log_{10}{\left(\frac{B_1}{B_2}\right)}}{\dB}\\ &= \qty{10 \cdot \log_{10}{\left(\frac{\qty{2,5}{\kilo\hertz}}{\qty{0,5}{\kilo\hertz}}\right)}}{\dB}\\ &\approx \qty{7}{\dB}\end{split}$

* Bandbreite wird kleiner $\rightarrow$ Rauschpegel verringert sich um etwa $\qty{7}{\dB}$
</fragment>
