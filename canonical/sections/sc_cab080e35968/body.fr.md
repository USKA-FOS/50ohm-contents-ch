Ce chapitre traite des bases des liaisons fixes et des règlements associés pour leur exploitation. Un traitement plus approfondi des aspects techniques se trouve dans le chapitre [sec:paketvermittelte_netzwerke].

Une liaison fixe est une liaison radio établie de manière permanente, servant à interconnecter des stations de radioamateur, par exemple des relais, des digipeaters ou des nœuds HAMNET. Les liaisons fixes peuvent faire partie d'installations de radioamateur non surveillées. L'exploitation de telles installations doit être déclarée à l'OFCOM conformément aux [règlements](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk) en vigueur. Pour une installation de radioamateur non surveillée, un indicatif d’appel de radioamateur de la catégorie HB9 est requis. Le responsable technique doit être joignable en permanence pendant l'exploitation. L'image [ref:n_linkstrecken_HB9AK-14] montre une installation d'antennes sur le Titlis à 2992 mètres d'altitude. Dans des emplacements comme celui de l'image [ref:n_linkstrecken_HB9AK], les conditions météorologiques sont exigeantes. Un alignement précis et stable vers la station correspondante à atteindre est préparé dans l'image [ref:n_linkstrecken_HB9].

<margin>
%[photo:127:n_linkstrecken_db0fc:Travaux de maintenance sur le nœud HAMNET DB0FC, au premier plan l'antenne directionnelle %pour la liaison fixe vers DB0BWL]
%
[photo:1001:n_linkstrecken_HB9AK-14:Emplacement Titlis, installation de la SWISS-ARTG, essais avec antennes 10 m ; en haut Peter HB9PAE, en bas Martin HB9AUR]

[photo:1002:n_linkstrecken_HB9AK:Les installations en haute montagne doivent résister à des conditions environnementales rudes]

[photo:1003:n_linkstrecken_HB9:Emplacement Titlis, installation de la SWISS-ARTG, Dieter HB9CJD en train de configurer la liaison HAMNET vers HB9BA (Weissenstein), un réflecteur de 85 cm pour 5 GHz]
</margin>

%TODO ARK : faire référence aux images dans le texte !
%TODO ARK : pour l'image du Titlis, 1001, couper la bordure noire à gauche !
%TODO ARK : Déplacer une des images dans la section 16.11 Réseaux à commutation de paquets !

<law>
- Des « Explications détaillées sur le service d'amateur » se trouvent dans la [Notice sur le radioamateurisme](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk) de l'OFCOM.

- Lien direct vers eGov pour la déclaration des [« Utilisations spéciales de fréquences »](https://www.egov.swiss/de/amateurfunk/spezielle-frequenznutzung-detail)

</law>
%EXR : dans la notice, les liaisons fixes ne sont pas mentionnées spécifiquement. Seuls les Echolinks (ceux-ci ont été déplacés vers « relais »).

Les liaisons fixes peuvent transmettre des données numériques ou servir de pont analogique entre des relais. Les liaisons fixes fonctionnent souvent dans la bande des $\unit{\giga\hertz}$ du spectre radioamateur. Plusieurs liaisons fixes interconnectées peuvent par exemple constituer le HAMNET (Highspeed Amateurradio Multimedia NETwork), un réseau IP exploité par des radioamateurs.

[question:NE405]

<indepth>
*Calcul de liaison*

Avec un [outil de calcul de liaison](http://ham.remote-area.net/linktool/index.php), on peut évaluer si une liaison hertzienne directionnelle entre deux emplacements est techniquement possible. Il prend en compte, entre autres, la fréquence, la distance, la puissance d'émission, les gains d'antenne, les pertes de câble et le *profil de terrain* entre les emplacements. L'outil calcule, entre autres, l'atténuation en espace libre, la puissance reçue et la marge de liaison, et aide ainsi à la planification des liaisons hertziennes directionnelles et HAMNET.

Pour une liaison hertzienne fiable, une zone de Fresnel aussi dégagée que possible est importante, en plus de la visée directe. La zone de Fresnel désigne une zone spatiale autour de la ligne de visée directe, dans laquelle des obstacles peuvent perturber la transmission radio par diffraction et atténuation supplémentaire.
</indepth>

% Modifications ARK
% Echolink supprimé, il appartient aux relais.
% Descriptions des liens créées ou complétées
% Outil de calcul de liaison décrit, à quoi il sert.
