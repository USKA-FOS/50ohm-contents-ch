Comme nous l’avons appris précédemment, les appareils radioamateurs et les lignes de transmission couramment utilisées en radioamateurisme ont généralement une impédance caractéristique de $\qty{50}{\ohm}$. Nous avons également appris qu’il se produit des réflexions indésirables aux points de connexion des lignes de transmission lorsque l’impédance caractéristique ne correspond pas.

Les antennes possèdent aussi une propriété similaire à l’impédance caractéristique, qui dépend de la disposition précise des éléments de l’antenne. Cette propriété est appelée impédance d’alimentation ou impédance au point d’alimentation. Comme pour la connexion de deux lignes de transmission avec des impédances caractéristiques différentes, il en va de même ici : si l’impédance d’alimentation de l’antenne ne correspond pas à l’impédance caractéristique de la ligne d’alimentation, alors des réflexions indésirables se produisent. Une partie de la puissance d’émission est réfléchie vers l’appareil radio et ne peut pas être rayonnée par l’antenne.

En revanche, lorsque l’impédance d’alimentation de l’antenne et l’impédance caractéristique de la ligne d’alimentation correspondent, assurant ainsi une transmission optimale de la puissance d’émission vers l’antenne, on dit qu’il y a *adaptation*.

<margin>
[photo:144:swr_meter:Un ROS-mètre simple pour déterminer le rapport d’ondes stationnaires]
</margin>

La qualité de l’adaptation de l’antenne peut être mesurée. En simplifiant, on détermine la quantité de puissance d’émission réfléchie par l’antenne. La valeur mesurée affichée par l’appareil de mesure s’appelle le *rapport d’ondes stationnaires*. L’abréviation SWR, dérivée du terme anglais « standing wave ratio », est généralement utilisée. Pour déterminer le ROS, on utilise un *ROS-mètre*, abrégé en *ROS-mètre*.

<indepth>
Un ROS-mètre mesure simultanément la puissance d’émission incidente que l’émetteur envoie vers l’antenne et la puissance réfléchie qui a été réfléchie. Cela peut être bien observé sur le ROS-mètre de la figure [ref:swr_meter_kreuzzeiger], qui affiche séparément la puissance incidente et réfléchie. Cependant, le ROS n’indique pas directement le rapport de ces deux valeurs mesurées, mais est calculé de manière un peu plus complexe comme $\text{SWR} = \frac {\sqrt{P_\text{V}}+\sqrt{P_\text{R}}} { \sqrt{P_\text{V}}-\sqrt{P_\text{R}}}$, où $P_\text{V}$ est la puissance incidente et $P_\text{R}$ la puissance réfléchie.
</indepth>

<margin>
[photo:143:swr_meter_kreuzzeiger:ROS-mètre à aiguilles croisées, aiguille gauche pour la puissance incidente et aiguille droite pour la puissance réfléchie ; pour lire le ROS, on suit la ligne verte vers le bas à l’intersection des deux aiguilles]
</margin>

[question:NI201]

---

<margin>
[photo:1011:n_swr_display:Affichage d’un émetteur-récepteur, échelle ROS encadrée en orange]
</margin>

Les émetteurs-récepteurs modernes intègrent déjà un ROS-mètre. L’affichage se trouve généralement sur l’écran, voir la figure [ref:n_swr_display]. Sous la fréquence, deux échelles partagent une barre commune : en haut celle du S-mètre (S), en bas celle du ROS-mètre (SWR). On reconnaît l’échelle ROS au fait qu’elle commence à $\num{1}$ et se termine à $\infty$.

<attention>
Le ROS-mètre et le S-mètre semblent similaires mais sont différents : le ROS-mètre mesure le rapport d’ondes stationnaires lors de l’émission et le S-mètre mesure l’intensité du signal lors de la réception.
</attention>

[question:NF101]

---

Si l’émetteur-récepteur n’intègre pas de ROS-mètre, on peut aussi utiliser un ROS-mètre externe. Il est alors connecté comme sur la figure [ref:n_trx_kabel_swr_antenne] entre l’appareil radio et l’antenne. On dit aussi : « Le ROS-mètre est inséré entre l’émetteur-récepteur et l’antenne ».

[question:NI202]

Si une antenne est parfaitement adaptée à la ligne d’alimentation (par exemple le câble coaxial), le ROS-mètre affiche une valeur de $\num{1}$. C’est la meilleure valeur réalisable. Toute la puissance est alors absorbée par l’antenne. Aucune puissance n’est réfléchie vers l’émetteur.

<margin>
[picture:670:n_trx_kabel_swr_antenne:Schéma de principe d’un ROS-mètre entre l’émetteur-récepteur et l’antenne]
</margin>

[question:NG301]
[question:NI203]

---

Si aucune antenne n’est connectée à l’émetteur-récepteur ou si la ligne de transmission est soit interrompue soit court-circuitée, la valeur ROS est pratiquement infinie ($\infty$). En effet, un câble ouvert ou court-circuité réfléchit toute la puissance d’émission. Dans le pire des cas, cela peut même détruire l’émetteur de l’appareil radio.

<indepth>
Outre les deux valeurs *ROS* $\num{1}$ et l’infini ($\infty$), les valeurs $\num{2}$ et $\num{3}$ sont également assez marquantes. Pour une valeur ROS de $\num{2}$, $\qty{11}{\percent}$ de la puissance d’émission est réfléchie vers l’émetteur ; pour une valeur ROS de $\num{3}$, c’est $\qty{25}{\percent}$. Sur les émetteurs-récepteurs modernes, les dommages à l’émetteur sont évités en réduisant automatiquement la puissance d’émission dans l’appareil radio.
</indepth>

Un ROS très mauvais, par exemple proche de l’infini, peut aussi être obtenu si l’adaptation de l’antenne est très mauvaise ou si la ligne de transmission est endommagée.

[question:NG302]
[question:NG303]

Si une antenne mal adaptée est connectée à un appareil radio avec ROS-mètre via un long câble coaxial, la valeur ROS affichée peut être nettement meilleure que ce à quoi on pourrait s’attendre compte tenu de la mauvaise adaptation. La cause en est une forte atténuation du câble, qui réduit non seulement le signal se dirigeant vers l’antenne, mais aussi le signal réfléchi.

[question:NG208]
