<margin>
[picture:542:n_digital_voice_repeaternetwork:Réseau de relais pour la voix numérique : Relais DB0FZ avec connexion Internet, hotspot DN9YI et relais DB0HOB avec liaison hertzienne vers DB0FZ]
</margin>

La voix peut également être transmise numériquement, par exemple avec les procédés de transmission DMR, D-Star, C4FM et M17. Cela peut se faire, selon le procédé, avec un ordinateur ou avec un appareil radio adapté. Cela permet de communiquer avec des radioamateurs du monde entier via des relais VHF ou UHF interconnectés. Si deux relais ou plus sont interconnectés, les émissions reçues par l'un des relais peuvent être relayées via un réseau, par exemple le HAMNET ou Internet, et retransmises sur d'autres stations connectées. Pour obtenir l'accès à un tel réseau de relais, on peut également exploiter chez soi un soi-disant hotspot. Un hotspot ne peut être exploité que sous surveillance, c'est-à-dire qu'il doit être éteint lorsqu'on n'est pas sur place, à moins qu'il ne soit déclaré à l'OFCOM comme station télécommandée. Sur les ondes courtes, les liaisons vocales numériques sont principalement établies directement, par exemple avec FreeDV.

<webmargin>
| l: Abréviation | X: Procédé de transmission |
| D-STAR | Digital Smart Technologies for Amateur Radio |
| C4FM | Continuous 4-level frequency modulation |
| DMR | Digital Mobile Radio |
| M17 | Procédé de transmission open source |
[table:n_dv_uebertragungsverfahren:Procédés de transmission fréquemment utilisés pour la radiotéléphonie numérique]
</webmargin>

[question:NE404]

---

Dans la transmission vocale numérique, les signaux vocaux sont convertis en un flux de données avant la transmission. Plusieurs de ces flux de données peuvent également être transmis en succession périodique et rapide. On appelle cela TDMA (Time Division Multiple Access) ou multiplexage temporel. Ainsi, deux liaisons vocales ou plus utilisent quasiment simultanément la même fréquence. Pour un appareil radio, cela signifie qu'il doit constamment basculer rapidement entre l'émission et la réception lorsque la touche PTT est enfoncée, afin de ne pas perdre le rythme.

<margin>
[picture:474:n_digital_voice_tdma:TDMA avec trois liaisons sur une fréquence]
</margin>

<tip>
La plupart des amplificateurs de puissance externes ne peuvent pas basculer aussi rapidement entre l'émission et la réception que le TDMA l'exigerait. Par conséquent, pour le DMR et d'autres procédés utilisant des créneaux temporels, seuls des amplificateurs de puissance adaptés à cet effet peuvent être utilisés. Sinon, il arrive que la fréquence soit occupée non seulement pendant son propre créneau temporel. Cela peut perturber les émissions d'autres stations sur la même fréquence.
</tip>

[question:NE403]

---

Contrairement aux émissions analogiques, pour lesquelles seules la fréquence et le type de modulation doivent généralement être connus pour établir une liaison avec un autre participant, la voix numérique nécessite souvent plus de réglages, par exemple le groupe de conversation, la salle ou le réflecteur pour interconnecter des relais, ou le créneau temporel TDMA à utiliser.

<indepth>
Selon le procédé, il peut également y avoir une multitude d'autres réglages, par exemple dans le DMR, le code des couleurs, qui permet à plusieurs groupes d'utilisateurs de partager une fréquence sans s'entendre mutuellement. De tels paramètres doivent être correctement réglés sur l'appareil avant le début d'une liaison pour que celle-ci puisse s'établir.
</indepth>

[question:NE402]

Outre la radiotéléphonie FM, les procédés numériques DMR, D-Star ou C4FM sont souvent utilisés sur les émetteurs-récepteurs portatifs VHF/UHF et via les relais.

[question:NE307]

% Tableau masqué : Il n'est pas abordé dans le texte et il n'est pas complet.
%<webmargin>
%| l: Procédé | l: Identification propre | l: Appel de groupe | l: Appel direct | X: Autres |
%| M17 | Indicatif d’appel | - | Indicatif d’appel | Channel Access Number (CAN), débit de transmission (1600 ou 3200 bit/s) |
%| FreeDV | - | - | - | Mode (1600, 700C, 700D, 700E, 2020) |
%| DMR | DMR-ID | Talkgroup | DMR-ID | Code des couleurs (1 à 4, généralement 1 en radioamateurisme), créneau temporel (TS 1 ou TS 2) |
%| C4FM | Indicatif d’appel | Réflecteur | - | |
%| D-Star | Indicatif d’appel | ? | ? | |
%[table:n_digital_voice_verfahren:Procédés pour la voix numérique et réglages possibles]
%</webmargin>

<latexonly>
\newpage
</latexonly>
