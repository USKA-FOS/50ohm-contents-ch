% Base légale VEMV : https://www.fedlex.admin.ch/eli/cc/2016/18/de
% Base légale VNF : https://www.fedlex.admin.ch/eli/cc/2020/1024/de
% OFCOM : https://www.bakom.admin.ch/de/praezisierungen-zur-konformitaet-von-amateurfunkanlagen
% Mention : https://www.etsi.org/deliver/etsi_en/301400_301499/30148915/02.02.01_60/en_30148915v020201p.pdf

Non seulement les émissions non désirées rayonnées par l'antenne peuvent causer des interférences. L'émetteur-récepteur lui-même ou ses câbles d'alimentation peuvent également rayonner de l'énergie haute fréquence sous forme d'ondes radio. De plus, des signaux parasites haute fréquence peuvent pénétrer dans le réseau électrique. Ainsi, même avec une antenne éloignée, des appareils électroniques situés à proximité de l'émetteur-récepteur ou connectés au réseau électrique dans le voisinage peuvent être perturbés.

Fondamentalement, tout type d'appareil électronique peut être perturbé. Les conséquences possibles sont par exemple :
* Des bruits provenant des haut-parleurs
* Une panne temporaire de l'accès Internet ou du Wi-Fi
* Des problèmes de réception radio ou télévision
* Des erreurs dans la régulation des chauffages

<law>

- La base légale pour la compatibilité électromagnétique est l'**ordonnance sur la compatibilité électromagnétique** ([VEMV](https://www.fedlex.admin.ch/eli/cc/2016/18/de)). Les exceptions pour les installations de radioamateurisme sont régies par [art. 3](https://www.fedlex.admin.ch/eli/cc/2016/18/de#art_3).

- Les exceptions à l'évaluation de conformité pour les installations de radioamateurisme sont régies par [art. 25](https://www.fedlex.admin.ch/eli/cc/2016/24/de#art_25) de l'**ordonnance sur les installations de télécommunication** (FAV). L'OFCOM les explique dans les [Précisions concernant la conformité des installations de radioamateurisme](https://www.bakom.admin.ch/de/praezisierungen-zur-konformitaet-von-amateurfunkanlagen).

- Pour les appareils de radioamateurisme mis sur le marché, la **norme européenne harmonisée** s'applique :
[ETSI EN 301 489-15](https://www.etsi.org/deliver/etsi_en/301400_301499/30148915/02.02.01_60/en_30148915v020201p.pdf)

- L'OFCOM fait référence à cette norme pour les bandes de radioamateurisme inférieures à 10 GHz dans les exigences techniques d'interface [RIR1101 « Installations de radioamateurisme »](https://www.ofcomnet.ch/api/RIR/1101).

- Les mesures en cas d'interférences sont régies par [art. 15](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_15) de l'**ordonnance sur l'utilisation du spectre des fréquences de radiocommunication** (OUS).

</law>

Les kits ainsi que les appareils de radioamateurisme construits ou modifiés par soi-même pour usage personnel sont exemptés de la VEMV ([art. 3](https://www.fedlex.admin.ch/eli/cc/2016/18/de#art_3)) et de l'évaluation de conformité selon la FAV ([art. 25](https://www.fedlex.admin.ch/eli/cc/2016/24/de#art_25)).

*Qu'est-ce que cela signifie concrètement ?*

**HB9 est aussi « La licence pour bricoler »**

* Les radioamateurs avec un certificat de compétence CEPT (HB9) peuvent construire eux-mêmes et modifier leurs propres installations.
* Avec la licence d’initiation NOVICE (HB3), seuls les appareils disponibles dans le commerce peuvent être utilisés ; la partie émettrice ne doit pas être modifiée.

*Ces appareils peuvent-ils donc perturber arbitrairement ?*

Non. L'exception n'est pas un blanc-seing. Si une installation cause des interférences, l'OFCOM peut en déterminer la cause et ordonner des mesures pour y remédier. Si une installation ne correspond pas, par exemple, à l'état de la technique, les coûts de l'enquête sont facturés à l'exploitant (art. 15 OUS).

Ce privilège exige donc une utilisation responsable : celui qui construit ou modifie lui-même une installation doit veiller à ce qu'elle fonctionne techniquement correctement et que les émissions non désirées restent aussi faibles que possible. Les valeurs limites pour les émissions non désirées dans le Règlement des radiocommunications de l'UIT ([n° 3.6](https://search.itu.int/history/HistoryDigitalCollectionDocLibrary/1.49.48.en.101.pdf#page=38) et annexe 3) s'appliquent également aux émetteurs construits par soi-même.

%Base légale : RR n° 3.6 (les stations d'émission doivent respecter l'annexe 3), n° 25.8 (le RR s'applique aux stations de radioamateurisme), annexe 3 tableau I ; RR en vigueur en Suisse : RS 0.784.403.1

*La compatibilité électromagnétique (CEM)* signifie : les appareils ne doivent pas se perturber mutuellement et doivent être eux-mêmes immunisés aux perturbations. Pour une station de radioamateurisme fixe, l'exploitant en est responsable. Il est donc dans son propre intérêt de construire l'installation avec une immunité suffisante aux perturbations. En revanche, les appareils de radioamateurisme mis sur le marché doivent satisfaire aux exigences de la FAV lors de leur mise sur le marché, y compris celles relatives à la compatibilité électromagnétique. Plus de détails sur les règlements correspondants se trouvent dans la section [sec:recht_zum_selbstbau].

%[question:VS001]
%VS001 Base légale VEMV art. 3 Exceptions : La présente ordonnance ne s'applique pas à : d. les kits à monter par des radioamateurs et les installations mises sur le marché qui sont modifiées par ces personnes et pour ces personnes
%[question:VS002]
%VS002 Base légale VEMV art. 3 Exceptions : La présente ordonnance ne s'applique pas à : c. les installations de radiocommunication selon l'article 2 alinéa 1 lettre a de l'ordonnance du 25 novembre 2015 sur les installations de télécommunication pour la participation au radioamateurisme, à l'exception des installations mises sur le marché
[question:VS003]
[question:VS004]
%VS004 Base légale : RIR1101 (https://www.ofcomnet.ch/api/RIR/1101) --> EN 301 489-15 (vérifier encore l'attribution)

Parmi les mesures les plus importantes pour la compatibilité électromagnétique (CEM) figurent le *blindage* et la *mise à la terre* des appareils et des parties d'appareils dans lesquels des oscillations haute fréquence se produisent. Ces mesures peuvent agir dans les deux sens : elles protègent contre les perturbations provenant d'autres appareils et aident à éviter que d'autres appareils soient perturbés.

[question:NK101]
[question:NJ101]
[question:NK102]