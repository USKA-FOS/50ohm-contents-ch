Lors de l'exploitation d'émetteurs – notamment d'émetteurs de forte puissance – diverses perturbations des appareils et installations électroniques peuvent survenir. Nous avons vu comment se comporter face à ces *perturbations gênantes* dans la section [sec:stoerungen_vermeiden]. Ici, nous examinons les causes techniques et les contre-mesures. Fondamentalement, les appareils électroniques peuvent être perturbés de deux manières :

- Une *émission directe* se produit lorsque la haute fréquence pénètre directement dans l'électronique d'un appareil via l'antenne de réception (figure [ref:e_antenne_einstrahlung]) ou à cause d'un boîtier insuffisamment blindé (figure [ref:e_direkteinstrahlung]) et y provoque des perturbations.
- Des *courants entrants* se produisent lorsque la haute fréquence pénètre dans un appareil via des conducteurs ou des câbles, comme par exemple l'alimentation secteur, le câble d'antenne, les câbles de haut-parleur, etc. (figure [ref:e_einstroemung])

Ces voies peuvent apparaître seules ou combinées. Les connaître facilite la recherche de la cause et le choix de la mesure appropriée.

<margin>
[picture:744:e_antenne_einstrahlung:Émission directe via l'antenne de réception]
[picture:746:e_direkteinstrahlung:Émission directe dans un appareil]
[picture:747:e_einstroemung:Courants entrants via les câbles de connexion]
</margin>

<indepth>
On distingue :
  
- Les *perturbations conduites* – elles sont transmises par des conducteurs électriques (par ex. câbles secteur, signaux ou données).
  
- Les *perturbations rayonnées (ou par champ)* – elles se propagent sous forme d'ondes électromagnétiques dans l'espace libre.
  
</indepth>

[question:EJ102]
[question:EJ101]

Même lors d'une exploitation conforme à la loi d'un émetteur, des perturbations peuvent survenir sur la réception d'autres fréquences chez des récepteurs situés à proximité immédiate. En raison des fortes puissances d'émission des stations de radioamateur et de l'utilisation d'antennes à haut gain, des intensités de champ très élevées peuvent apparaître localement et dans la zone de rayonnement des antennes. Celles-ci peuvent surmoduler les récepteurs et leurs étages de réception, ce qui peut entraîner une réduction de la sensibilité du récepteur jusqu'au blocage complet de la réception. Cela peut par exemple empêcher les télécommandes de portes de garage de fonctionner normalement. Pour une box Internet, la réception télévision peut être interrompue. Souvent, les éclairages LED, commandés par des capteurs capacitifs, sont également perturbés par des émissions. On parle ici de *surmodulation* ou de *perturbation gênante* des appareils.

[question:EJ106]
[question:EJ107]
[question:EJ103]
[question:EJ112]

---

Contre les perturbations gênantes, diverses mesures aident, comme par exemple :

%- Réduction de la puissance d'émission de l'installation de radioamateur % Ce devrait être le dernier recours !
- Blindage des appareils ou câbles sensibles
- Installation de filtres et de selfs de mode commun du côté réception du voisin
- Mise en place d'une mise à la terre HF efficace
- Utilisation d'antennes extérieures pour la réception

Nous allons examiner ces mesures plus en détail ci-après.

Si plusieurs signaux de réception forts apparaissent simultanément dans une installation de réception (par ex. par la réception d'un émetteur local d'un autre service de radiocommunication et d'une station de radioamateur puissante à proximité), des harmoniques indésirables et leurs produits de mélange peuvent apparaître dans le récepteur en raison de la surmodulation des étages de réception du récepteur. C'est ce qu'on appelle l'*intermodulation*. L'intermodulation provoque des *signaux fantômes* qui n'apparaissent qu'en présence des signaux impliqués.

[question:EJ120]

Même dans une chaîne stéréo éteinte, de forts signaux HF peuvent, par redressement dans l'étage final BF sur des composants non linéaires comme des transistors, entraîner des bruits audibles dans les haut-parleurs. Des contacts corrodés entre métaux (oxydes métalliques) ont également la propriété de pouvoir créer des effets de redressement dus à des non-linéarités. Ainsi, lors d'émissions de la station de radioamateur, des produits de mélange indésirables peuvent apparaître du côté émission ou réception, pouvant entraîner une perturbation gênante de la réception télévision et radio.

[question:EJ113]
[question:EJ121]


Toutes les perturbations gênantes ne peuvent pas être résolues par des mesures côté émission. Souvent, l'appareil perturbé lui-même n'est pas adapté au lieu d'utilisation concerné, ne respecte pas les prescriptions légales en vigueur, ou les câbles d'alimentation et les blindages ne sont pas dimensionnés suffisamment contre les émissions directes ou courants entrants haute fréquence. Dans de tels cas, il est judicieux de proposer aux personnes concernées des mesures permettant de résoudre les problèmes.

Une mesure possible consiste à blinder les modules HF autant que possible avec un boîtier métallique fermé.

[question:EJ108]

Si une antenne d'émission ondes courtes se trouve à proximité et parallèle à une ligne de courant alternatif de $\qty{230}{\volt}$, des courants haute fréquence peuvent être couplés dans le réseau électrique. Pour minimiser les perturbations dans sa propre maison, il est recommandé d'utiliser une mise à la terre HF séparée pour les antennes d'émission. La section [sec:schutzerdung_2] explique la différence avec la mise à la terre de protection.

[question:EJ109]
[question:EJ111]

Une autre possibilité est l'*installation de filtres dans les câbles d'alimentation des appareils* ainsi que des *selfs de mode commun (bobinages)* sur les câbles d'alimentation.

En particulier, des filtres peuvent être installés côté appareil perturbé (par ex. radio FM ou DAB+) dans le chemin de réception. Par exemple, un émetteur ondes courtes (par ex. $\qty{28}{\mega\hertz}$) peut perturber la réception DAB+ ($\qtyrange{174}{230}{\mega\hertz}$). En installant un filtre passe-haut, l'influence du signal de l'émetteur radioamateur peut être nettement réduite : les composantes fréquentielles en dessous de la bande de réception – dans cet exemple donc les ondes courtes – sont supprimées, de sorte que les étages de réception de l'appareil ne sont plus surmodulés.

[question:EJ116]
[question:EJ117]

Souvent, le signal d'émission d'une station de radioamateur à proximité locale d'autres appareils est couplé dans les récepteurs ou appareils perturbés via la tresse des câbles coaxiaux ou des câbles d'alimentation. Si des perturbations surviennent ainsi, une *self de mode commun* devrait être installée sur les câbles d'alimentation de l'appareil perturbé. Une self de mode commun bloque les *courants de mode commun* sur la tresse et l'âme de l'appareil perturbé. Comme selfs de mode commun, on utilise typiquement des noyaux toroïdaux ou des noyaux à charnière en ferrite. Une autre possibilité pour éviter les perturbations sur les câbles de commande d'installations et appareils électriques est l'utilisation de câbles de commande blindés (par ex. pour les interphones, lignes téléphoniques, etc.)

[question:EJ118]
[question:EJ119]
[question:EJ115]
[question:EJ114]

%De mauvaises conditions de réception côté appareil perturbé (par ex. antenne TV de chambre pour la réception) peuvent également plus facilement entraîner des perturbations sur la %réception. Une contre-mesure possible serait l'utilisation d'une antenne extérieure éventuellement avec des préfiltres appropriés.

%[question:EJ123]
