## Modulation par déplacement de phase (PSK)

* Procédé de modulation numérique pour la transmission de données
* Les symboles sont représentés par différentes positions de phase d'une porteuse
* L'amplitude et la fréquence de la porteuse restent identiques pour une PSK idéale
* Lors du changement de symbole, la position de phase peut changer

--- style="font-size: smaller;"

## PSK en représentation temporelle

<left>
[picture:705:a_psk:Phasenumtastung (Phase-Shift Keying)]
</left>
<right>
* L'amplitude reste constante
* L'information est contenue dans la *position de phase*
* Lors du passage entre deux symboles, la phase peut changer brusquement
* Si le même symbole est retransmis, la position de phase reste également identique
</right>

--- style="font-size: smaller;"

## Modulation par déplacement de phase binaire (BPSK)

<left>
[picture:1101:a_psk_mapping:BPSK im Konstellationsdiagramm]
</left>
<right>
* Deux positions de phase différentes
* Deux symboles possibles
* Ainsi, $\num{1}$ bit par symbole peut être transmis
* Exemple : $\qty{0}{\degree}$ → $0$ et $\qty{180}{\degree}$ → $1$
* Les deux points de signal sont opposés dans le diagramme de constellation
</right>

<note>
La forme la plus simple de modulation par déplacement de phase est la BPSK. Les deux symboles possibles ont la même amplitude, mais leurs phases diffèrent de 180 degrés.

Remarque marginale : Mathématiquement, la BPSK peut également être générée en multipliant la porteuse par +1 ou -1 selon la valeur du bit. La multiplication par -1 correspond à un déphasage de 180 degrés :

$-\sin(\omega t)=\sin(\omega t+\qty{180}{\degree})$

Le choix de 0 degré et 180 degrés n'est pas obligatoire. Par exemple, 90 degrés et 270 degrés seraient également possibles.
</note>

---

[question:AE401]

---

## Plus de positions de phase – plus de symboles

* Avec plus de positions de phase, plus de symboles différents peuvent être représentés
* Ainsi, plusieurs bits peuvent être regroupés en un symbole

<fragment>
* *BPSK* : $\num{2}$ symboles → $\num{1}$ bit par symbole
* *QPSK* : $\num{4}$ symboles → $\num{2}$ bits par symbole
* *8-PSK* : $\num{8}$ symboles → $\num{3}$ bits par symbole
</fragment>

---

[question:AE402]

---

## Modulation par déplacement de phase en quadrature (QPSK)

* La QPSK utilise quatre positions de phase différentes
* Ainsi, quatre symboles différents sont disponibles
* Deux bits sont regroupés en un symbole : $00$, $01$, $10$, $11$
* Chaque symbole QPSK transmet ainsi $\num{2}$ bits

--- style="font-size: smaller;"

## QPSK dans le diagramme de constellation

<left>
[picture:1059:a_qpsk:I/Q-Diagramm für ein QPSK-Mapping]
</left>
<right>
Dans cet exemple :

* $11$ → $\qty{45}{\degree}$
* $01$ → $\qty{135}{\degree}$
* $00$ → $\qty{225}{\degree}$
* $10$ → $\qty{315}{\degree}$

<fragment>
* Tous les points de signal ont la même amplitude
* Les positions de phase sont décalées de $\qty{90}{\degree}$ les unes par rapport aux autres
* Les quatre points se trouvent sur un cercle
</fragment>
</right>

<note>
L'affectation des combinaisons de bits aux positions de phase individuelles n'est pas fondamentalement fixée. Cependant, l'émetteur et le récepteur doivent utiliser le même mapping.

Le mapping utilisé ici correspond également à la représentation dans le texte pédagogique et dans l'applet suivante.
</note>

--- style="font-size: smaller;"

## Code de Gray en QPSK

<left>
[picture:1059:a_qpsk_gray:I/Q-Diagramm für ein QPSK-Mapping]
</left>
<right>
* Les symboles adjacents ne diffèrent chacun que d'*un bit*
* Une telle affectation est appelée *code de Gray*

<fragment>
Exemple :

$11 \leftrightarrow 01 \leftrightarrow 00 \leftrightarrow 10$
</fragment>

<fragment>
Si un symbole adjacent est détecté par erreur à cause du bruit, cela ne génère souvent qu'une seule erreur de bit.
</fragment>
</right>

<note>
Le mapping est choisi de sorte que les points adjacents dans le diagramme de constellation ne diffèrent que d'un bit.

Lors du passage de 11 à 01, par exemple, seul le premier bit change. Il en va de même pour les autres points de signal adjacents, y compris 10 et 11.
</note>

--- style="font-size: smaller;"

<left>
[include:applet_qpsk]
</left>

<right>
### QPSK avec bruit
* Le bruit modifie l'amplitude et la phase du signal reçu
* Les valeurs reçues se dispersent autour des symboles QPSK idéaux
* Le récepteur décide pour le symbole le plus proche
* Si une limite de décision est dépassée, une erreur de symbole se produit
</right>

<note>
L'applet montre non seulement les symboles QPSK idéaux, mais aussi la situation au niveau du récepteur.

Les croix marquent les quatre points de signal idéaux. Les petits points colorés représentent les valeurs reçues bruitées. À cause du bruit et d'autres perturbations, l'amplitude et la phase du signal reçu changent.

Les zones colorées en arrière-plan sont les zones de décision du récepteur. Le récepteur attribue une valeur reçue au symbole idéal le plus proche.

Tant qu'un point bruité se trouve dans la zone de décision du symbole initialement envoyé, le symbole est correctement détecté. Si le point dépasse une limite de décision à cause d'un bruit important, un autre symbole est détecté à la place.

Avec « Retransmettre », le même flux de bits est retransmis avec un nouveau bruit. Ainsi, on peut bien voir que, malgré les mêmes symboles envoyés, des valeurs reçues légèrement différentes se produisent à chaque fois.

Avec l'augmentation du bruit, la probabilité d'erreurs de symbole et donc de bits augmente. Grâce à un codage de canal approprié, beaucoup de ces erreurs peuvent être détectées et corrigées.
</note>

--- style="font-size: 0.8em;"

## ASK et PSK dans le diagramme de constellation

* Avec *ASK*, les symboles diffèrent principalement par leur amplitude
  * distance différente de l'origine
  * même position de phase
* Avec *PSK*, les symboles diffèrent par leur position de phase
  * même distance de l'origine
  * angle différent
* Avec PSK, les points de signal se trouvent donc sur un cercle à amplitude égale
