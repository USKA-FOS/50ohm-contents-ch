Dans le chapitre [sec:unerwuenschte_aussendungen_1], nous avons déjà fait connaissance avec les émissions indésirables. De telles émissions doivent absolument être évitées, ce qui peut être réalisé par diverses mesures techniques – nous allons les aborder plus en détail dans cette leçon. Les émissions indésirables se produisent fréquemment dans les émetteurs radio à cause des *harmoniques*, c'est-à-dire des multiples entiers de la fréquence fondamentale, ainsi que par des *émissions parasites*, comme illustré dans la figure [ref:e_unerwuenschte_aussendungen_uebersicht]. Nous nous intéressons d'abord aux harmoniques, car elles peuvent affecter ou perturber d'autres services de radiocommunication. On parle de *perturbation* lorsque des émissions indésirables affectent la réception d'un autre système radio, par exemple par une qualité de transmission dégradée ou une perte d'informations. Un exemple typique est l'émission d'une harmonique d'un transceiver dans la bande radio FM, comme représenté dans la figure [ref:e_unerwuenschte_aussendungen_oberwelle]. Ici, la fréquence quintuple ($\qty{21,2}{\mega\hertz}\cdot 5 = \qty{106}{\mega\hertz}$) de la fréquence fondamentale provoque une perturbation. Nous examinerons les émissions parasites à la fin de cette leçon.

<law>
[VNF Art. 2](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_2)
</law>

<margin>
[picture:1008:e_unerwuenschte_aussendungen_uebersicht:Émissions indésirables par harmoniques (OW) et émissions parasites (NA)]
</margin>

<margin>
[picture:745:e_unerwuenschte_aussendungen_oberwelle:Perturbation de la réception radio FM par l'harmonique d'une émission radioamateur]
</margin>

---

La mesure des émissions indésirables d'un émetteur s'effectue – contrairement à la mesure PEP – toujours à la sortie de l'émetteur en incluant l'éventuel mesureur de ROS, les dispositifs d'adaptation supplémentaires et les filtres passe-bas éventuellement utilisés (cf. figure [ref:e_unerwuenschte_aussendungen_trx]).
Ceci garantit que seules les émissions indésirables qui peuvent atteindre l'antenne sont mesurées. Un analyseur de spectre est l'instrument de mesure le plus adapté pour cela. Nous examinerons plus en détail comment une telle vérification est effectuée, à quoi ressemble le spectre de fréquence des harmoniques et quelles prescriptions légales et normatives s'appliquent, uniquement dans la section [sec:unerwuenschte_aussendungen_3].

<margin>
[picture:917:e_unerwuenschte_aussendungen_trx:Mesure des émissions indésirables]
</margin>

[question:EJ209]

Un signal d'émission idéal, qui émet uniquement sur une fréquence souhaitée, devrait être un sinus idéal. Celui-ci ne contient aucun autre composant de fréquence en dehors de la fréquence fondamentale.

[question:EJ201]

<indepth>
Les formes de signal qui ne sont pas sinusoïdales et qui contiennent en particulier des « coins et arêtes » nets, sont composées de nombreuses composantes sinusoïdales de fréquence différentes et contiennent de nombreuses composantes harmoniques. En particulier lorsque les émetteurs sont surmodulés, les signaux auparavant sinusoïdaux sont souvent déformés ou leur amplitude est écrêtée. Cela génère également des composantes harmoniques massives. Toute déviation de la forme sinusoïdale idéale doit donc être évitée pour les signaux d'émission idéaux. Nous aborderons ce sujet plus en détail dans la section [sec:unerwuenschte_aussendungen_3]. Cependant, vous pouvez déjà expérimenter ce phénomène avec cette applet.

[include:fourier]

</indepth>

---

Pour la suppression des harmoniques, on utilise généralement des *filtres d’harmoniques* dans le domaine des ondes courtes. Leur caractéristique est conçue de sorte que les fréquences en dessous d'une certaine fréquence de coupure traversent le filtre presque sans atténuation, tandis que les fréquences au-dessus de cette limite ne sont pas transmises ou sont fortement atténuées. Un *filtre d’harmoniques* est donc un *filtre passe-bas*, comme nous l'avons déjà vu dans la section [sec:schwingkreis_1]. La réponse en fréquence d'un tel passe-bas est représentée dans la figure [ref:e_ua_tiefpass]. La figure [ref:e_ua_tiefpass_selbstbau] montre un filtre passe-bas auto-constitué de condensateurs et de bobines enroulées sur des noyaux toroïdaux. Lorsqu'on change de bande sur un émetteur multibandes, un filtre d’harmoniques approprié est généralement sélectionné. On entend alors souvent le clic d'un relais qui effectue cette commutation.

L'importance de ce sujet est démontrée par le grand nombre de questions d'examen à ce sujet. Cependant, avec les connaissances sur les harmoniques et les passe-bas, elles peuvent être répondues très facilement.

<margin>
[picture:591:e_ua_tiefpass:Réponse en fréquence d'un filtre passe-bas]
</margin>

<margin>
[photo:320:e_ua_tiefpass_selbstbau:Filtre passe-bas auto-construit]
</margin>

---

[question:EJ202]
[question:EJ204]
[question:EJ205]
[question:EJ206]
[question:EJ207]
[question:EJ208]
[question:EJ203]

<indepth>
[picture:593:bandpass:Réponse en fréquence d'un filtre passe-bande]
  
Une autre possibilité pour supprimer les harmoniques est l'utilisation d'un filtre passe-bande. Les filtres passe-bande sont souvent utilisés dans les émetteurs monobandes ainsi que dans les émetteurs pour les domaines VHF/UHF/SHF. Ici, il faut souvent aussi supprimer les composantes de signal qui se produisent lors de la préparation du signal d'émission et qui peuvent également se trouver en dessous de la fréquence d’émission.
</indepth>

Comme mentionné précédemment, les signaux sinusoïdaux sont essentiels pour éviter les composantes harmoniques. Ceci est réalisé entre autres en faisant fonctionner les étages de l'émetteur, en particulier les étages finaux de puissance d'un émetteur, sans distorsion. Si le point de fonctionnement d'un étage final d'émetteur est réglé à nouveau, il faut absolument vérifier ensuite sa linéarité et la pauvreté en harmoniques de l'émission.

[question:EF404]

Les émissions indésirables peuvent également apparaître à proximité immédiate du signal d'émission proprement dit (cf. figure [ref:e_unerwuenschte_aussendungen_uebersicht]) et affectent donc souvent d'autres radioamateurs sur la même bande. De telles perturbations sont difficiles ou impossibles à supprimer avec des filtres et devraient donc être évitées dès le début de la préparation du signal par des mesures appropriées. Ces *émissions parasites* – également appelées produits secondaires et communément désignées par « splatter » – se produisent souvent à cause d'un réglage trop élevé de l'amplificateur de microphone dans l'émetteur, ce qui élargit involontairement le signal d'émission.

[question:EJ213]
[question:EJ214]

Il en va de même pour les procédés de transmission numériques, comme par exemple Packet Radio. Pour éviter les émissions parasites et les dépassements de la bande passante autorisée, on peut soit limiter l'excursion, soit réduire l'amplification BF, en particulier pour les émetteurs FM modulés en AFSK.

[question:EJ212]

La stabilité de l'oscillateur utilisé dans l'émetteur peut également entraîner des émissions en dehors des limites de la bande ou perturber des stations voisines. C'est particulièrement possible avec les anciens appareils auto-construits sans oscillateurs stabilisés au quartz. Les transceivers ondes courtes modernes, mais aussi les appareils auto-construits et les kits actuels, disposent généralement d'oscillateurs de référence très stables.

[question:EJ216]
