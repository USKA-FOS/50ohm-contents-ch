Contrairement à la modulation qui a lieu du côté de l'émetteur, la démodulation des signaux dans le *récepteur* permet de reconvertir un signal modulé, par exemple, en BF pour le rendre audible ou de générer une séquence de bits dans le cas d'une transmission numérique.

Selon le *type de modulation* utilisé à l'émission, une démodulation correspondante doit être effectuée côté récepteur. Différents concepts de *circuit* permettent cette démodulation. Nous examinerons le fonctionnement de la modulation numérique dans un chapitre ultérieur. Dans ce chapitre, nous nous concentrerons d'abord sur la démodulation des signaux analogiques.

Les signaux modulés en amplitude (AM) sont les plus simples à démoduler.
Les signaux AM peuvent être démodulés à l'aide d'un démodulateur d'enveloppe, comme illustré dans la figure [ref:demodulator_huellkurvendemodulator_am]. Pour ce faire, le signal haute *fréquence* est d'abord sélectionné selon la *fréquence de réception* souhaitée, par exemple à l'aide d'un *circuit oscillant* accordé, puis redressé par une *diode*. Un *condensateur* placé après la *diode* se charge à la *valeur de crête* instantanée du *signal* et se décharge simultanément via une *résistance* connectée en parallèle avec une constante de temps appropriée. Cette constante de temps est nettement supérieure à la *durée d’une période* du signal HF, mais nettement inférieure à la *durée d’une période* du signal BF.

<margin>
[picture:141:demodulator_huellkurvendemodulator_am:Démodulateur d'enveloppe pour la démodulation des signaux AM]
</margin>

[question:AD501]

À la connexion X dans la figure [ref:demodulator_huellkurvendemodulator_am_2], la tension de crête redressée du signal HF est représentée, qui chute légèrement entre les crêtes du signal HF selon la constante de temps de la *résistance* connectée en parallèle au *condensateur*. L'enveloppe du *signal* correspond ainsi à la BF modulée, qui est superposée à un *signal* en dents de scie (*fréquence porteuse*) en raison de la constante de temps du *condensateur*, et correspond au *signal* de la figure [ref:demodulator_huellkurvendemodulator_am_abbx]. Dans les étapes de *traitement* BF suivantes (non représentées), les résidus de cette *fréquence porteuse* sont ensuite filtrés, de sorte que la BF pure reste comme *signal de sortie* (cf. figure [ref:demodulator_huellkurvendemodulator_am_clean]).

<margin>
[picture:607:demodulator_huellkurvendemodulator_am_2:Démodulateur d'enveloppe pour la démodulation des signaux AM avec représentation du *signal d'entrée* FI, présent à l'*entrée* du *démodulateur*]
[picture:146:demodulator_huellkurvendemodulator_am_abbx:*Signal* démodulé au point X du démodulateur d'enveloppe]
[picture:147:demodulator_huellkurvendemodulator_am_clean:*Signal* filtré à la *sortie* du démodulateur d'enveloppe]
</margin>

[question:AD502]

---
<margin>
[picture:841:demodulator_flankendiskriminator:*Circuit oscillant* utilisé comme discriminateur de flanc]

[picture:149:demodulator_flankendiskriminator_schaltung:Discriminateur de flanc FM]
</margin>

Un *circuit* très similaire au démodulateur d'enveloppe précédent peut être utilisé pour démoduler les signaux FM.
À partir de la *fréquence intermédiaire* dans le *récepteur* FM, le *signal* entre, comme le montre la figure [ref:demodulator_flankendiskriminator], dans un *circuit oscillant* qui est *accordé* avec sa *fréquence de résonance* $f_\text{res}$ légèrement au-dessus ou en dessous de la fréquence FI $f_\text{FI}$. Ainsi, le *signal* FM à démoduler se trouve sur la flanc du *circuit oscillant* et convertit les variations de *fréquence* de la FM en variations d'amplitude. À l'aide du *démodulateur* AM placé ensuite, le *signal* FM maintenant converti en un *signal* AM est alors démodulé et rendu audible. Ce *circuit*, illustré dans la figure [ref:demodulator_flankendiskriminator_schaltung], est appelé discriminateur de flanc.

[question:AD504]

---

Les signaux modulés en FM peuvent également être démodulés à l'aide d'une PLL (*boucle à verrouillage de phase*) (cf. figure [ref:demodulator_pll]). Dans une PLL, un *oscillateur* commandé en tension (VCO) est couplé en suivi de *fréquence* à un *signal d'entrée* via une *boucle à verrouillage de phase*. Lorsque la *fréquence* du *signal d'entrée* change (FM), la tension de commande du VCO suit la modulation FM. Cette tension de commande correspond alors exactement à la modulation du *signal* FM et donc à la BF modulée, et peut être prélevée à la PLL pour un *traitement* ultérieur.

<margin>
[picture:77:demodulator_pll:PLL pour la démodulation des signaux FM]
</margin>

[question:AD505]

---

Pour démoduler les signaux modulés en BLU, on utilise un *détecteur de produit*. Il s'agit essentiellement d'un *mélangeur en anneau*, que nous avons découvert dans [sec:mischer_2], qui utilise comme *signaux d'entrée* la FI du *récepteur* et un BFO (*Beat Frequency Oscillator*). En mélangeant (produit) ces deux *signaux d'entrée*, l'un des produits de mélange est le *signal* BF souhaité, qui peut être prélevé à la *sortie* pour un *traitement* ultérieur. Pour une intelligibilité optimale de la BF démodulée, le BFO doit être *accordé* sur la *fréquence* de la *fréquence porteuse* supprimée du *signal* BLU.


<indepth>
[picture:153:demodulator_produktdetektor:*Détecteur de produit* pour la démodulation des signaux BLU]
[picture:1125:a_produktdetektor_spannung:Exemple de tensions sur le *détecteur de produit*]

Pour la démodulation d'un *signal* BLU, un *détecteur de produit* est souvent utilisé. Celui-ci peut par exemple être construit comme un *mélangeur en anneau*. Comme *signaux d'entrée*, il reçoit le *signal* BLU sur la *fréquence intermédiaire* (FI) et le *signal* d'un *Beat Frequency Oscillator (BFO)*.

Le fonctionnement peut être expliqué de manière simplifiée avec un *mélangeur* commuté. Le *signal* BFO commute le *mélangeur en anneau* alternativement dans deux états. De manière simplifiée, on peut donc imaginer le BFO comme un *signal* qui commute entre les valeurs $+1$ et $-1$, comme le montre la partie supérieure de la figure [ref:a_produktdetektor_spannung].

Le *signal* FI est ainsi alternativement transmis inchangé ou inversé dans sa polarité. Dans la représentation simplifiée, le *signal* FI peut donc être considéré comme le produit du *signal* BF et du *signal* de commutation BFO :

$u_\mathrm{FI}(t)=u_\mathrm{BF}(t)\cdot s_\mathrm{BFO}(t)$

Dans le *détecteur de produit*, ce *signal* est à nouveau multiplié par le *signal* BFO :

$u_\mathrm{FI}(t)\cdot s_\mathrm{BFO}(t)=u_\mathrm{BF}(t)\cdot s_\mathrm{BFO}(t)\cdot s_\mathrm{BFO}(t)$

Puisque le *signal* de commutation BFO simplifié ne prend que les valeurs $+1$ et $-1$, on a :

$s_\mathrm{BFO}^2(t)=1$

Ainsi, la composante basse *fréquence* qui reste est le *signal* BF d'origine :

$u_\mathrm{BF}(t)=u_\mathrm{FI}(t)\cdot s_\mathrm{BFO}(t)$

Outre le *signal* BF souhaité, d'autres produits de mélange haute *fréquence* sont générés lors de l'opération de mélange. Ceux-ci sont supprimés à la *sortie* du *détecteur de produit* par un *passe-bas*.

Pour que le *signal* BF d'origine soit récupéré avec la bonne hauteur tonale, la *fréquence* du BFO doit être réglée pour correspondre à la *fréquence* de la *fréquence porteuse* supprimée du *signal* BLU.
</indepth>

[question:AD506]

