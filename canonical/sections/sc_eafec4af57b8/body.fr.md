Dans la modulation par déplacement de phase (Phase-Shift Keying, PSK), les différents symboles sont représentés par différentes positions de phase d’une porteuse. L’amplitude et la fréquence de la porteuse restent inchangées. En revanche, lors du passage d’un symbole au suivant, la position de phase peut changer.

La figure [ref:a_psk] montre un signal PSK dans le temps. Aux limites des symboles, on peut voir que l’oscillation se poursuit avec une position de phase différente.

<margin>
[picture:705:a_psk:Phasenumtastung (Phase-Shift Keying)]
</margin>

---

La forme la plus simple est la modulation par déplacement de phase binaire (Binary Phase-Shift Keying, BPSK). Elle offre deux positions de phase différentes et donc deux symboles possibles. Par exemple, les positions de phase $\qty{0}{\degree}$ et $\qty{180}{\degree}$ peuvent être utilisées et associées aux valeurs binaires $0$ et $1$. La figure [ref:a_psk_mapping] montre un mapping possible des deux valeurs binaires sur les deux symboles BPSK.

Comme les deux symboles ne diffèrent que par leur position de phase et que leur amplitude est identique, les deux points se trouvent opposés sur un cercle dans le diagramme de constellation.

<margin>
[picture:1101:a_psk_mapping:BPSK im Konstellationsdiagramm]
</margin>

<indepth>
Pinaillage : À proprement parler, la BPSK avec les angles $\qty{0}{\degree}$ et $\qty{180}{\degree}$ peut aussi être considérée comme une technique ASK, où l’amplitude du signal porteur est commutée entre une valeur négative et une valeur positive. Une multiplication par $-1$ entraîne un déphasage de $\qty{180}{\degree}$ pour un signal sinusoïdal :

$-\sin(\omega t)=\sin(\omega t+\qty{180}{\degree})$

Ceci est un cas particulier. D’autres angles de phase, comme par exemple $\qty{90}{\degree}$ et $\qty{270}{\degree}$, seraient également possibles, leurs deux phases de symbole étant également séparées de $\qty{180}{\degree}$ l’une de l’autre.
</indepth>

[question:AE401]

---

Avec plus de deux positions de phase différentes, on peut représenter davantage de symboles. Cela permet de regrouper plusieurs bits en un seul symbole.

---

Dans la modulation par déplacement de phase en quadrature (Quadrature Phase-Shift Keying, QPSK), quatre positions de phase différentes et donc quatre symboles possibles sont disponibles. Comme il existe quatre combinaisons possibles de deux bits, chaque symbole peut transmettre deux bits.

Pour comparaison :

* BPSK : $\num{2}$ symboles → $\num{1}$ bit par symbole
* QPSK : $\num{4}$ symboles → $\num{2}$ bits par symbole
* 8-PSK : $\num{8}$ symboles → $\num{3}$ bits par symbole

[question:AE402]

Examinons maintenant la QPSK dans le diagramme de constellation. Les quatre symboles possibles ont la même amplitude, mais diffèrent par leur position de phase. C’est pourquoi les quatre points de signal se trouvent sur un cercle. La figure [ref:a_qpsk] montre un mapping possible des quatre combinaisons de bits $00$, $01$, $10$ et $11$ sur les quatre symboles QPSK.

<margin>
[picture:1059:a_qpsk:I/Q-Diagramm für ein QPSK-Mapping]
</margin>

---

Dans cet exemple, les positions de phase suivantes sont utilisées :

* $11$ correspond à $\qty{45}{\degree}$
* $01$ correspond à $\qty{135}{\degree}$
* $00$ correspond à $\qty{225}{\degree}$
* $10$ correspond à $\qty{315}{\degree}$

<margin>
L’applet suivante illustre la modulation numérique QPSK. Dans un système réel, le signal est influencé par le bruit et d’autres perturbations. Ainsi, les points de signal reçus ne se situent pas exactement sur les positions idéales, mais s’en écartent à la fois en amplitude et en phase. L’applet simule cela en ajoutant du bruit. Les croix marquent les quatre symboles QPSK idéaux. Chaque point coloré est une valeur de réception bruitée. Le récepteur l’assigne au symbole le plus proche. Les zones colorées en arrière-plan sont les zones de décision du récepteur. Tant qu’une valeur de réception bruitée se trouve dans la zone du symbole initialement envoyé, le symbole est correctement reconnu. Si un point franchit, à cause d’un bruit important, une limite vers une zone adjacente, le récepteur choisit le mauvais symbole. Cependant, grâce au codage de canal, beaucoup de ces erreurs peuvent être corrigées. Nous aborderons cela dans une section ultérieure.

[include:applet_qpsk]
</margin>

Les quatre positions de phase sont décalées chacune de $\qty{90}{\degree}$ l’une par rapport à l’autre. Le récepteur peut déterminer, sur la base de la position de phase détectée, quel symbole et donc quelle combinaison de bits a été transmise.

L’association des combinaisons de bits aux différentes positions de phase n’est pas définie de manière unique. Ce qui compte initialement, c’est seulement que chaque symbole soit associé à une combinaison de bits unique.

En pratique, le mapping est souvent choisi de sorte que les combinaisons de bits des points de signal adjacents ne diffèrent que par un seul bit. Une telle association est appelée *code de Gray*. Si un point de signal adjacent est reconnu par erreur à cause du bruit, cela ne conduit souvent qu’à une seule erreur binaire.

Le diagramme de constellation rend ainsi visible une différence essentielle entre ASK et PSK : avec l’ASK, les symboles diffèrent par leur distance à l’origine et se trouvent généralement uniquement sur l’axe I positif, tandis qu’avec la PSK, ils diffèrent par leur angle. Avec la PSK, les points de signal se trouvent donc sur un cercle pour une amplitude égale.
