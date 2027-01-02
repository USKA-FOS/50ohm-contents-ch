Les circuits intégrés sont des circuits complexes réalisés sur un substrat semi-conducteur. Ils constituent ainsi une simplification essentielle pour la réalisation de circuits électroniques.

[question:AC601]

<margin>
[photo:334:a_ic:Émetteur ondes courtes TinyWhisper de la JKU Linz et de la JMU Würzburg réalisé sous forme de circuit intégré en technologie CMOS 130 nm]
</margin>

Il existe une classe spéciale de circuits intégrés : les Monolithic Microwave Integrated Circuits (MMIC). Ils combinent à la fois des composants actifs et passifs sur le même substrat. Ils sont typiquement conçus pour une impédance d'entrée et de sortie de $\qty{50}{\ohm}$. Avec eux, un gain élevé et large bande est possible avec peu de composants.

[question:AC602]
[question:AC603]
[question:AC604]

---

Pour résoudre les exercices de l'examen, il est utile d'examiner d'abord plus en détail le circuit de la figure [ref:a_mmic].

Les condensateurs $C_1$ et $C_3$ servent de condensateurs de couplage. Ils laissent passer les signaux HF, mais bloquent la tension continue. Cela empêche la transmission de tensions continues entre les différents étages du circuit et qu'elles influencent le point de fonctionnement.

La bobine d’arrêt dans la ligne d'alimentation $U_\mathrm{CC}$ empêche les signaux HF de s'échapper via l'alimentation électrique. Pour la haute fréquence, la bobine d’arrêt présente une résistance élevée et agit donc comme un blocage. Le condensateur $C_2$ sert à découpler la tension d'alimentation en HF. Il dérive les composantes HF résiduelles vers la masse et assure que la tension d'alimentation reste stable du point de vue HF. Avec la bobine d’arrêt, il forme un découplage HF de la tension de service. Nous apprendrons plus tard à connaître ce circuit sous le nom de « Bias-T ».

Une particularité de nombreux MMIC est que la tension d'alimentation est fournie via la sortie. La résistance $R_\text{BIAS}$ règle alors le point de fonctionnement du MMIC.

<margin>
[picture:773:a_mmic:Circuit MMIC]
</margin>

Selon l'énoncé de l'exercice, on peut d'abord déterminer la chute de tension aux bornes de la résistance $R_\text{BIAS}$ à partir de la chute de tension aux bornes du MMIC. Avec la valeur de résistance connue, on peut ensuite calculer le courant traversant le circuit. Le même courant traverse également le MMIC, ce qui permet par exemple de déterminer la puissance dissipée thermique.

Les exercices suivants peuvent donc être résolus de manière très similaire aux circuits déjà connus avec des transistors bipolaires.

[question:AF425]
[question:AF426]
[question:AF427]

% Une simplification essentielle pour la réalisation de circuits électroniques
% est l'utilisation de circuits intégrés.
% Un circuit intégré contient dans un boîtier un circuit électronique complexe,
% qui a été fabriqué sur une puce.

% "Info supplémentaire" Applications pratiques :
% Amplificateur opérationnel : voir section ...
% Amplificateur basse fréquence : voir section ...
% Amplificateur micro-ondes MMIC : voir section ...
% Circuit combiné mélangeur et oscillateur : voir section ...
% Récepteurs complets : voir section ...
% Circuits numériques : voir section ...
% Circuits PLL : voir section ...

% Avec quelques composants externes, on peut par exemple réaliser un amplificateur audio, un oscillateur avec mélangeur ou même un récepteur ondes courtes complet.
% Image d'un CI avec désignation type et schéma bloc, par exemple LM386
% Pour les fréquences à partir d'environ 100 MHz, on utilise des Monolithic Microwave Integrated Circuit (MMIC).
% Image MMIC MSA 0686 ou ERA 3
% Il s'agit d'un amplificateur qui peut amplifier en large bande la bande de fréquences de 100 MHz à 2 GHz d'environ 20 dB
% et qui est adapté en entrée et en sortie pour une charge de 50 ohm.
% Il suffit de régler le courant pour le point de fonctionnement selon la fiche technique, afin que le MMIC ne soit pas non plus surchargé thermiquement.
% Pour cela, avec une tension de service donnée, il faut calculer une résistance et sa charge électrique.

% Comme le MMIC possède un boîtier pour la technologie SMD, il est nécessaire de réaliser également le câblage externe en technologie SMD.
% La structure globale de l'amplificateur sera ainsi nettement plus petite qu'auparavant avec une technologie de circuits discrets.
% Image comparaison circuit discret et MMIC



