Les débits de transmission de données réalisables en pratique varient considérablement selon le procédé de transmission et les conditions radio. Le Wi‑Fi et la 5G peuvent atteindre, dans des conditions optimales, des débits de transmission de données allant jusqu’à l’ordre du gigabit par seconde. FT8, en revanche, peut être utilisé même dans des conditions difficiles, mais ne transmet que quelques bits par seconde.

Le débit de transmission de données réalisable dépend de la bande passante utilisable et du rapport signal / bruit ($P_\text{S}/P_\text{N}$). À partir de ces deux grandeurs, on peut calculer avec la loi de Shannon‑Hartley le débit de transmission de données théoriquement maximal pour un canal de transmission :

$C=B \cdot \log_2 \left(1+{\dfrac{P_\text{S}}{P_\text{N}}}\right) \unit{\bit\per\second}$

[question:AE416]

---

Une valeur facile à retenir apparaît pour un rapport signal / bruit de $\qty{0}{\dB}$. Ici, la bande passante en $\unit{\hertz}$ correspond exactement au débit de transmission de données maximal en $\unit{\bit\per\second}$. Des rapports signal / bruit plus faibles permettent des débits de transmission de données plus faibles, des rapports signal / bruit meilleurs permettent des débits de transmission de données plus élevés. Avec cette aide‑mémoire, on peut répondre rapidement aux questions d’examen correspondantes sans calculs longs.

<margin>
Si on substitue $\frac{P_\text{S}}{P_\text{N}} = \qty{0}{\dB}$, c’est‑à‑dire le facteur $\num{1}$, on obtient :
  
$\begin{split} C&=B \cdot \log_2 \left(1+1\right) \unit{\bit\per\second}\\ C&=B \cdot \log_2 \left(2\right) \unit{\bit\per\second}\\C &= \qty{B}{\bit\per\second}\end{split}$
</margin>

---

Lorsqu’on souhaite transmettre nettement plus de bits par seconde que la bande passante disponible en $\unit{\hertz}$, le rapport signal / bruit requis augmente fortement. Il n’est donc pratiquement pas possible d’obtenir des débits de transmission de données élevés sur des liaisons à bande étroite en ondes courtes. C’est pourquoi le HAMNET, en tant que réseau de données rapide, est généralement exploité dans la partie supérieure des UHF et la partie inférieure des SHF, où des bandes passantes plus importantes sont disponibles.

<indepth>
Ici, seule la puissance du bruit située dans la bande passante utilisée est prise en compte. Certains logiciels informatiques utilisent cependant la puissance du bruit d’un canal de $\qty{2,5}{\kilo\hertz}$ de large, même si le signal utile réel est nettement plus étroit ; il s’agit cependant d’une autre grandeur qui ne peut pas être directement insérée dans la formule de la loi de Shannon‑Hartley.
</indepth>

En réduisant le débit de transmission de données, on peut développer des procédés qui nécessitent non seulement une faible bande passante, mais fonctionnent également avec un rapport signal / bruit extrêmement faible. Des exemples en sont les procédés de transmission numérique comme WSPR ou FT8, qui n’échangent que quelques caractères par unité de temps. Ainsi, même dans de mauvaises conditions radio, la transmission d’un message court est possible.

[question:AE417]
[question:AE418]
[question:AE420]
[question:AE419]

Il faut noter que la loi de Shannon‑Hartley ne détermine qu’une limite supérieure pour le débit de transmission de données réalisable. Les débits de transmission de données réellement atteignables se situent toujours en‑dessous. Ce n’est qu’à l’aide de bons procédés de correction d’erreurs, que nous découvrirons plus tard, que l’on peut s’approcher de cette limite supérieure.
