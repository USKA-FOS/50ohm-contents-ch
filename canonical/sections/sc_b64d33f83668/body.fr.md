Un relais permet une portée plus grande que ce qui est souvent possible avec une liaison directe entre deux stations de radioamateur. Les relais sont généralement installés sur des sites exposés, par exemple sur des sommets de montagnes, des immeubles de grande hauteur, des clochers d'église et d'autres tours. Il existe également des relais dans des satellites qui tournent autour de la terre.

S'il y a par exemple une montagne entre deux stations radio, il est impossible d'émettre à travers la montagne. Un relais sur le sommet de la montagne permet néanmoins d'établir une liaison, car les deux stations peuvent atteindre directement le relais.

<margin>
[picture:648:n_relaisfunkstellen_aufbau:Schéma d'une station relais avec des utilisateurs]
</margin>

La structure et la fonction d'un relais terrestre sont représentées schématiquement dans l'image [ref:n_relaisfunkstellen_aufbau]. L'émission et la réception se font sur des fréquences différentes. L'exemple numérique provient du relais de l'Üetliberg ZH.

---

<law>
Lien direct vers eGov pour la [page de déclaration](https://www.egov.swiss/de/amateurfunk/spezielle-frequenznutzung-detail)

Document d'information sur le radioamateurisme de l'OFCOM ; chapitre 1.3 : [Exploitation de stations non surveillées](https://www.bakom.admin.ch/dam/de/sd-web/o7l5gAQXyfUB/Merkblatt%20Amateurfunk_DE.pdf#page=4) (page 4)

VNF, [art. 44](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_44) al. 2 : Seules les sociétés de radioamateurs peuvent exploiter des installations de radioamateur non surveillées.
</law>

En Suisse, seules les sociétés de radioamateurs peuvent exploiter des relais, car seules elles sont autorisées à exploiter des stations non surveillées.

Les sociétés de radioamateurs qui souhaitent établir une station non surveillée sont soumises à l’obligation de déclaration auprès de l’OFCOM (enregistrement). Cette déclaration doit être obtenue auprès de l’OFCOM avant la mise en service.
Pour garantir une utilisation sans interférence des fréquences de l’installation non surveillée, il est recommandé de procéder préalablement à une coordination des fréquences. À cet effet, la société peut s’adresser à l’USKA (contact : [qrg@uska.ch](mailto:qrg@uska.ch)), qui la soutient sur une base volontaire. Ensuite, elle peut effectuer la déclaration auprès de l’OFCOM via le portail eGov.
% Sollte das auf die "einführende Infoseite" fernbediente_automatische_stationen?
[question:VN007]



%L’indicatif d’appel d’un relais commence généralement par DB0, DM0 ou DO0 selon le [plan des indicatifs](https://50ohm.de/rzp).

%TODO : helvétiser le plan des indicatifs – si tant est qu’il existe

%La définition officielle des répéteurs est un peu plus aride : *« Relaisfunkstelle » : une station de radioamateur télécommandée (également dans les satellites), qui émet à distance des émissions de radioamateur reçues, des parties de celles-ci ou d’autres signaux injectés ou stockés, et sert ainsi à augmenter la portée des stations de radioamateur.*
%La question suivante sur cette définition peut également être résolue par élimination si l’on sait ceci :
%* Les relais ne sont pas exploités avec des indicatifs d’appel personnels.
%* Les relais ne sont généralement pas occupés en permanence.
%* Les relais ne doivent pas nécessairement être situés dans des endroits géographiquement exposés.
%[question:VD118]
% existe-t-il une base légale HB à ce sujet ?

---
% ARK : Les décalages ont été vérifiés avec la liste des relais de l’USKA (tableau du 17.12.2026).
Les relais sont également appelés répéteurs ou relaisfunkstellen. On peut les reconnaître au fait qu’ils émettent régulièrement leur indicatif d’appel, par exemple HB9UF pour le relais de l’Üetliberg.

Un relais reçoit sur sa fréquence d’entrée le signal d’une station de radioamateur et le réémet simultanément sur sa fréquence de sortie. Pour que l’émetteur du relais ne perturbe pas son propre récepteur, les fréquences d’émission et de réception sont généralement différentes. L’écart entre la fréquence d’émission et la fréquence de réception est appelé décalage de fréquence ou simplement décalage. Les décalages couramment utilisés en Suisse sont indiqués dans le tableau [ref:n_relaisfunkstellen_ablage].

<margin>
| r : Bande | X : Décalage |
| $\qty{10}{\meter}$ | $\qty{100}{\kilo\hertz}$ |
| $\qty{6}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{2}{\meter}$ | $\qty{600}{\kilo\hertz}$ |
| $\qty{70}{\centi\meter}$ | $\qty{7,6}{\mega\hertz}$ |
| $\qty{23}{\centi\meter}$ | $\qty{28}{\mega\hertz}$ ou $\qty{35}{\mega\hertz}$ |
[table:n_relaisfunkstellen_ablage:Décalage de fréquence]
</margin>

Par exemple, les fréquences du relais $\qty{70}{\centi\meter}$ HB9UF sur le Pilatus sont indiquées comme suit :
* Fréquence d’entrée : $\qty{431,200}{\mega\hertz}$
* Décalage : $\qty{-7,600}{\mega\hertz}$
* Fréquence de sortie : $\qty{438,800}{\mega\hertz}$

[question:BE401]
[question:BE402]
[question:BE403]

<indepth>
Certains relais fonctionnent également en mode dit *crossband*. Cela signifie : une station émet et reçoit sur une bande (par exemple $\qty{70}{\centi\meter}$), une autre station sur le même relais, mais sur une autre bande (par exemple $\qty{2}{\meter}$). Le contrôle du relais achemine les conversations sur les deux bandes. Une conversion du mode d'émission peut également avoir lieu, par exemple de SSB vers FM.
</indepth>

Un relais qui transmet non pas de la parole mais des données est appelé digipeater. Un digipeater est capable de recevoir et de réémettre des paquets de données. La particularité ici est que l'émission peut se faire partiellement ou avec un décalage temporel. De même, les paquets de données peuvent être répétés ou des champs de données individuels peuvent être modifiés.

[question:NF118]

---

<margin>
L'image montre le montage d'une antenne de liaison montante sur le campus de Windisch pour le relais Pilatus du [groupe UHF](https://hb9uf.ch) de l'USKA.

[photo:1000:nea_linkstrecken_antenne_Pilatus:Travaux de maintenance sur le campus de Windisch,HB9DWW et HB9ZGF lors du montage de l'antenne de liaison montante « Echolink » pour le relais Pilatus]
</margin>


Avant de pouvoir commencer à opérer via un relais, il faut connaître ses particularités techniques et ses paramètres. Pour certains relais, des réglages supplémentaires sur son propre émetteur-récepteur sont nécessaires, en plus de la fréquence, pour garantir un fonctionnement sans interférences. Outre la FM analogique (modulation de fréquence), des procédés numériques, comme par exemple DMR et D-Star, sont utilisés pour la transmission de la parole.

Pour qu'un relais FM ne soit pas activé par des interférences, il ne réagit généralement qu'aux signaux porteurs d'un ton spécifique. Il existe deux procédés pour cela :
* *Sous-ton (CTCSS)* [index:CTCSS] : Ton appareil radio émet pendant toute la durée de l'émission un ton grave, à peine audible. Les relais HB9UF sur l'Uetliberg et le Pilatus exigent $\qty{71,9}{\hertz}$. Si le sous-ton est absent ou mal réglé, le relais reste muet.
* *Appel par ton* [index:Tonruf] : Tu émet brièvement au début un ton audible de $\qty{1750}{\hertz}$, généralement via une touche dédiée. Ce procédé n'est plus utilisé que par quelques relais en Suisse.

Certains relais, par exemple ceux de HB9UF, émettent également le sous-ton eux-mêmes. Tu peux alors activer sur ton appareil radio le *squelch tonal* [index:Tonsquelch] (affichage par ex. *TSQ*) : le haut-parleur ne s'ouvre que si le sous-ton correct est reçu. Ainsi, tu n'entends pas les interférences ni les autres stations sur la même fréquence.

%<tip>
%Les informations sur les relais, leurs paramètres techniques et particularités sont disponibles auprès du groupe local DARC le plus proche, de la personne responsable des relais ou sur Internet.
%</tip>
<tip>
Les fréquences, les tonalités, les modes de fonctionnement et les espacements des canaux des relais suisses se trouvent dans la [liste des relais de l'USKA](https://uska.ch/de/funkamateure/repeater-liste-und-bandplaene/hb-voice-repeater-list/).
</tip>

[question:NE309]
[question:NE308]

Un réglage important est la bande passante du canal en mode FM. Rappelons-nous : la bande passante indique la « place » occupée dans le spectre des fréquences par l'émission. Il y a d'une part le FM large (Wide-FM) pour un espacement des canaux de $\qty{25}{\kilo\hertz}$. Il est affiché par exemple sous la forme *FM-W*. D'autre part, il y a le FM à bande étroite (Narrow-FM), conçu pour un espacement des canaux de seulement $\qty{12,5}{\kilo\hertz}$ et affiché par exemple sur l'appareil radio comme *FM-N*. En Suisse, les deux espacements de canaux sont répandus. Les relais avec $\qty{12,5}{\kilo\hertz}$ n'aiment pas du tout que les signaux soient trop larges. Car cela peut générer des signaux déformés et perturber les fréquences des relais voisins.

Inversement, avec un relais à espacement des canaux de $\qty{25}{\kilo\hertz}$, tu ne dois pas régler le FM à bande étroite. L'excursion de ton signal serait alors trop faible, et tu serais entendu silencieux. De plus, ton appareil radio pourrait reproduire l'émission du relais de manière déformée.

[question:BE407]
[question:BE417]

% ARK : Règle issue du règlement allemand, non incluse dans l'OFCOM, l'ONF et la notice de l'OFCOM.
%L'exploitation radioélectrique via des stations de radioamateur télécommandées doit en principe être autorisée à tous les radioamateurs disposant d'un indicatif d’appel attribué. Pour garantir un fonctionnement sans interférences, l'opérateur peut toutefois exclure d'autres radioamateurs de l'utilisation de la station de radioamateur.
%La BNetzA doit en être informée.

Lors de l'exploitation radioélectrique via des stations relais, les transmissions doivent être aussi courtes que possible afin que les stations mobiles et portables puissent utiliser le relais plus facilement, en particulier si elles ne se trouvent que temporairement dans la zone de réception. Entre les transmissions, il convient de faire une pause pour permettre à d'autres stations de s'annoncer.

[question:BE406]
[question:BE404]

Lors d'une entrée vocale simultanée de deux stations différentes, l'émission du relais est perturbée jusqu'à devenir illisible. Pour éviter ce qu'on appelle le *doublage*, il convient toujours d'effectuer une transmission correcte entre les utilisateurs du répéteur. Cela signifie également ne commencer l'émission qu'une fois que la station précédente a terminé sa propre émission.

---

% ------------------------------
%YPA : Demande à EVT : Expliquer la marge approfondie sur la transmission ordinaire

%EVT : J'ai créé le texte correspondant. Cependant, il est trop long pour une marge (2860 caractères espaces inclus).

%YPA : Dans ce cas, créer une section dédiée dans le chapitre 18 pour cela. Y faire référence dans 4.9. Mise en œuvre seulement en janvier. Ouvrir un issue pour cela.

%EVT : Issue #133 ouverte : https://github.com/USKA-FOS/50ohm-contents-ch/issues/133
% ------------------------------

[question:NE310]
[question:BE405]


Il existe une particularité dans l'évaluation d'une liaison radio via une station relais. Comme l'intensité du signal avec laquelle on reçoit le correspondant radio est celle du relais et non celle du correspondant radio, on renonce à l'indiquer. Dans le rapport, seule la lisibilité (R) est évaluée.

---

<indepth>
**Rapport correct pour les liaisons radio via un relais** <br/> Pour une liaison radio directe en phonie, je donne un rapport RS (par ex. 59). Si la même liaison radio a lieu via un relais, je ne peux pas évaluer l'intensité du signal de mon interlocuteur, car je ne reçois pas l'émission originale de mon interlocuteur, mais la retransmission par le relais. Par conséquent, seule une déclaration sur la compréhensibilité du signal reçu peut être faite. Le rapport se limite au R du rapport RST : « Ton rapport : R = 5 ». Avec « R=5 », il entre également dans le journal et sur la carte QSL. Si on le souhaite, on peut ajouter oralement (sans inscription dans le champ RST du journal et sur la carte QSL) : « ... et je reçois le relais avec S = 9 ».
</indepth>

[question:BE408]


%Dans l'annexe 1 déjà mentionnée de l'AFuV, on trouve également des prescriptions pour les puissances d'émission des stations relais. Au-dessus de 30 MHz, une station fonctionnant automatiquement peut être exploitée avec une puissance maximale de 50 W PIRE.
%[question:VD503]
% Existe-t-il une base légale HB ? 

% Titre de station relais changé en relais.
% Autres occurrences de station relais changées en relais.
% TODO pour l'hélvétisation du plan d'indicatifs inséré.
%YPA : Tout ce qui ressemble à l'Allemagne ou similaire désactivé (%)
%ARK a vérifié que tout ce qui est visible convient. Les détails seront élaborés plus tard (état au 31.12.26, 17h10)
