Dans la modulation par déplacement de phase (Phase-Shift Keying, PSK), les différents symboles sont représentés par différentes positions de phase d'une porteuse. L'amplitude et la fréquence de la porteuse restent inchangées. En revanche, lors du passage d'un symbole au suivant, la position de phase peut changer.

La figure [ref:a_psk] montre un signal PSK dans le temps. Aux limites des symboles, on peut voir que l'oscillation se poursuit avec une position de phase différente.

<margin>
[picture:705:a_psk:Modulation par déplacement de phase (Phase-Shift Keying)]
</margin>

---

La forme la plus simple est la modulation par déplacement de phase binaire (Binary Phase-Shift Keying, BPSK). Elle utilise deux positions de phase différentes et donc deux symboles possibles. Par exemple, les positions de phase $\qty{0}{\degree}$ et $\qty{180}{\degree}$ peuvent être utilisées et attribuées aux valeurs binaires $0$ et $1$. La figure [ref:a_psk_mapping] montre un mapping possible des deux valeurs binaires sur les deux symboles BPSK.

Comme les deux symboles ne diffèrent que par leur position de phase et que leur amplitude est identique, les deux points se trouvent à des positions opposées sur un cercle dans le diagramme de constellation.

<margin>
[picture:1101:a_psk_mapping:BPSK dans le diagramme de constellation]
</margin>

<indepth>
Pinaillage : À proprement parler, la BPSK avec les angles $\qty{0}{\degree}$ et $\qty{180}{\degree}$ peut aussi être considérée comme une technique ASK, où l'amplitude du signal porteur est commutée entre une valeur négative et une valeur positive. Une multiplication par $-1$ sur un signal sinusoïdal entraîne un déphasage de $\qty{180}{\degree}$ :

$-\sin(\omega t)=\sin(\omega t+\qty{180}{\degree})$

C'est un cas particulier. D'autres angles de phase, comme par exemple $\qty{90}{\degree}$ et $\qty{270}{\degree}$, seraient d'ailleurs possibles, leurs deux phases de symbole étant également séparées de $\qty{180}{\degree}$ l'une de l'autre.
</indepth>

[question:AE401]

---

Avec plus de deux positions de phase différentes, on peut représenter proportionnellement plus de symboles. Cela permet de regrouper plusieurs bits en un seul symbole.

---

Dans la modulation par déplacement de phase en quadrature (Quadrature Phase-Shift Keying, QPSK), quatre positions de phase différentes et donc quatre symboles possibles sont disponibles. Comme il existe quatre combinaisons binaires possibles à partir de deux bits, chaque symbole peut transmettre deux bits.

Pour comparaison :

* BPSK : $\num{2}$ symboles → $\num{1}$ bit par symbole
* QPSK : $\num{4}$ symboles → $\num{2}$ bits par symbole
* 8-PSK : $\num{8}$ symboles → $\num{3}$ bits par symbole

[question:AE402]

Examinons maintenant la QPSK dans le diagramme de constellation. Les quatre symboles possibles ont la même amplitude, mais diffèrent par leur position de phase. C'est pourquoi les quatre points de signal se trouvent sur un cercle. La figure [ref:a_qpsk] montre un mapping possible des quatre combinaisons binaires $00$, $01$, $10$ et $11$ sur les quatre symboles QPSK.

<margin>
[picture:1059:a_qpsk:Diagramme I/Q pour un mapping QPSK]
</margin>

---

Dans cet exemple, les positions de phase suivantes sont utilisées :

* $11$ correspond à $\qty{45}{\degree}$
* $01$ correspond à $\qty{135}{\degree}$
* $00$ correspond à $\qty{225}{\degree}$
* $10$ correspond à $\qty{315}{\degree}$

<margin>
L'applet suivant illustre la modulation QPSK numérique. Dans un système réel, le signal est affecté par le bruit et d'autres perturbations. Ainsi, les points de signal reçus ne se situent pas exactement sur les positions idéales, mais s'en écartent à la fois en amplitude et en phase. L'applet simule ceci en ajoutant du bruit. Les croix marquent les quatre symboles QPSK idéaux. Chaque point coloré est une valeur reçue bruitée. Sa couleur indique quel symbole a été envoyé. Le récepteur l'attribue au symbole le plus proche. Les zones colorées en arrière-plan sont les zones de décision du récepteur. Tant qu'une valeur reçue bruitée se trouve dans la zone du symbole initialement envoyé, le symbole est correctement reconnu. Si un point franchit, à cause d'un bruit important, une frontière vers une zone voisine, le récepteur décide en faveur du mauvais symbole. Cependant, grâce au codage de canal, beaucoup de ces erreurs peuvent être corrigées. Nous aborderons cela dans une section ultérieure.

[include:applet_qpsk]
</margin>

Les quatre positions de phase sont décalées les unes par rapport aux autres de $\qty{90}{\degree}$. Le récepteur peut déterminer, en fonction de la position de phase détectée, quel symbole et donc quelle combinaison binaire a été transmise.

L'attribution des combinaisons binaires aux positions de phase individuelles n'est pas définie de manière unique. L'essentiel est d'abord que chaque symbole se voie attribuer une combinaison binaire unique.

En pratique, le mapping est souvent choisi de sorte que les combinaisons binaires de points de signal adjacents ne diffèrent que par un seul bit. Une telle attribution est appelée *code de Gray*. Si un point de signal adjacent est reconnu par erreur à cause du bruit, cela ne conduit souvent qu'à une seule erreur binaire.

Le diagramme de constellation rend ainsi immédiatement visible une différence essentielle entre ASK et PSK : avec l'ASK, les symboles diffèrent par leur distance à l'origine et se trouvent généralement uniquement sur l'axe I positif, tandis qu'avec la PSK, ils diffèrent par leur angle. Avec la PSK, les points de signal se trouvent donc sur un cercle pour une amplitude égale.
