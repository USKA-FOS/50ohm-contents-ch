Jusqu'à présent, nous avons appris à connaître l'ASK et la PSK. Pour les deux procédés, il semble d'abord évident de choisir le nombre de symboles le plus grand possible, afin de pouvoir transmettre le plus d'informations possible par symbole. Mais alors un récepteur doit par exemple pouvoir distinguer entre de nombreuses amplitudes différentes. Ainsi, le procédé devient plus sensible aux interférences.

Pour atténuer ce problème, on peut recourir à une astuce : au lieu de modifier un seul paramètre (par exemple l'amplitude), deux paramètres sont modifiés par symbole, à savoir l'amplitude et la phase. Un symbole correspond alors à une combinaison d'une amplitude spécifique avec une position de phase spécifique. Ainsi, malgré un petit nombre d'amplitudes et de positions de phase différentes, on obtient néanmoins un plus grand nombre de symboles. À débit de symboles égal, on peut donc transmettre plus de bits par seconde. Ce procédé est appelé *modulation d'amplitude en quadrature* (QAM).

La figure [ref:a_8qam] montre un signal 8-QAM dans le temps. Chaque symbole possède une amplitude spécifique, une position de phase spécifique et une séquence de 3 bits, définie par le mapping. Chaque symbole peut ainsi transmettre trois bits. La figure [ref:a_16qam] montre un mapping 16-QAM dans le diagramme de constellation. Chaque symbole correspond à une combinaison d'une amplitude spécifique et d'une position de phase spécifique. Chaque symbole peut ainsi transmettre quatre bits.

<margin>
[picture:702:a_8qam:Évolution temporelle d'un signal 8-QAM, par symbole avec amplitude ($\num{0,5}$ ou $\num{1}$), position de phase et séquence de 3 bits]
[picture:1061:a_16qam:Diagramme I/Q pour un mapping 16-QAM]
</margin>

[question:AE403]

---

Après avoir appris la représentation I/Q, le diagramme de constellation et la modulation d'amplitude en quadrature, la question se pose de savoir comment un tel signal peut être généré techniquement. Pour cela, on peut utiliser un *modulateur I/Q*.

Un modulateur I/Q fonctionne avec deux porteuses de même fréquence, déphasées de $\qty{90}{\degree}$ l'une par rapport à l'autre. La première porteuse est pondérée par le signal I et la porteuse déphasée de $\qty{90}{\degree}$ par le signal Q. La figure [ref:a_iq_modulator] montre le schéma bloc d'un modulateur I/Q.

Ensuite, les deux porteuses modulées sont additionnées. Selon les valeurs de I et Q, il en résulte un signal avec une amplitude et une position de phase spécifiques. En modifiant les valeurs de I et Q, l'amplitude ainsi que la phase du signal résultant peuvent donc changer.

<margin>
[picture:196:a_iq_modulator:Schéma bloc d'un modulateur I/Q]
</margin>

<webonly>
<indepth>
Le tout peut être facilement décrit mathématiquement. Pour la somme d'une porteuse cosinus avec une autre porteuse cosinus déphasée de $\qty{90}{\degree}$, la relation suivante s'applique :

$ I(t)\cdot \cos\left(\omega t\right) + Q(t)\cdot \cos\left(\omega t + \qty{90}{\degree}\right)=A \cdot \cos\left(\omega t+\phi\right) $

Il en résulte un nouveau signal cosinus avec une amplitude de

$A=\sqrt{I(t)^2 + Q(t)^2}$ 

et un déphasage de 

$ \phi = \operatorname{atan2}\left(Q(t),I(t)\right)$

[include:applet_iq]
</indepth>
</webonly>

[question:AF632]
[question:AE404]

Dans un système numérique, les valeurs pour I et Q peuvent être générées très facilement en logiciel. Par exemple, un microcontrôleur, un processeur de signal ou un SDR associe à chaque symbole à transmettre deux valeurs numériques pour I et Q. Un point signal dans le diagramme de constellation correspond ainsi directement à une paire de valeurs $(I,Q)$.

Pour une 16-QAM, par exemple, quatre valeurs différentes pourraient être utilisées pour I et Q chacun. Leur combinaison donne les $\num{16}$ points signal différents. Le logiciel doit simplement fournir pour chaque symbole les valeurs I et Q correspondant au point signal souhaité.

Les valeurs numériques initialement numériques pour I et Q peuvent ensuite être converties en tensions analogiques par deux convertisseurs numérique-analogique et fournies au modulateur I/Q. Ainsi, pratiquement n'importe quel point souhaité dans le diagramme de constellation peut être généré par logiciel. Les *Software Defined Radios* (SDR) modernes utilisent exactement ce principe : une grande partie de la modulation n'est plus définie par des circuits analogiques câblés, mais par le calcul des signaux I et Q en logiciel.

---

Un modulateur I/Q n'est en aucun cas limité aux procédés de modulation numérique comme la QPSK ou la QAM. Au lieu de valeurs I et Q fixes individuelles, le logiciel peut également calculer des évolutions de signal continuellement variables pour I et Q. Cela permet également de générer des procédés de modulation analogiques.

Pour une modulation d'amplitude, par exemple, la longueur du vecteur signal résultant est modifiée. Pour une modulation de phase, son angle est modifié. Pour une modulation de fréquence également, la phase du vecteur signal est modifiée continuellement, la vitesse de ce changement de phase déterminant la fréquence instantanée. Avec deux signaux I et Q générés de manière appropriée, on peut également produire un signal à bande latérale unique (BLU).

Avec le même modulateur I/Q, on peut donc générer entre autres AM, FM, PM, BLU, PSK et QAM. Seuls les signaux I et Q doivent être calculés différemment à chaque fois. 

Le modulateur I/Q est en quelque sorte le « couteau suisse des modulateurs ». C'est aussi une raison essentielle de la grande flexibilité de la technique SDR moderne : le procédé de modulation utilisé est en grande partie déterminé par le logiciel, tandis que le matériel radiofréquence peut rester largement inchangé.
