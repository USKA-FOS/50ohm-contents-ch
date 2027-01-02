Un multimètre simple n’est pas adapté pour mesurer des résistances dépendantes de la fréquence. On peut à la place utiliser un analyseur de réseau vectoriel (VNA). Il s’agit d’un instrument de mesure actif qui, pour une plage de fréquences (une bande de fréquences réglable), détermine comment le courant et la tension se comportent l’un par rapport à l’autre (le rapport des amplitudes et le déphasage entre tension et courant).

<margin>
[photo:201:e_vna_tiefpassmessung:Mesure d’un filtre passe-bas de $\qty{0}{\mega\hertz}$ à $\qty{100}{\mega\hertz}$ avec une fréquence de coupure à $\qty{30}{\mega\hertz}$]
</margin>

---

On peut ainsi déterminer, par exemple, à quelle fréquence un circuit oscillant ou un filtre présente une résistance (ou une impédance) particulièrement élevée ou particulièrement faible (cf. figure [ref:e_vna_tiefpassmessung]). De même, on peut déterminer à quelle fréquence une antenne est en résonance, en observant le ROS sur une bande de fréquences, comme illustré dans la figure [ref:e_vna_swr].

<margin>
[photo:323:e_vna_swr:Mesure du ROS d’une antenne filaire alimentée à l’extrémité. Le ROS est proche de $\num{1}$ à $\qty{14}{\mega\hertz}$]
</margin>

[question:EI201]
[question:EI202]
[question:EI203]
[question:EI204]

De nombreux VNA doivent être étalonnés avant utilisation pour obtenir un résultat de mesure aussi précis que possible.

[question:EI205]

---

Pour l’étalonnage ainsi que pour le test de fonctionnement, on mesure souvent les états « ouvert » (résistance infinie), « court-circuit » (résistance proche de zéro) et « adapté » (résistance de charge correspondant à la résistance de sortie de l’appareil de mesure).

<margin>
[photo:327:e_vna_solt:Kit d’étalonnage SOL(T). De gauche à droite - Load, Open, Short]
</margin>

Avec une terminaison de ligne connectée (par exemple une résistance de terminaison de $\qty{50}{\ohm}$), le VNA doit afficher un ROS proche de $\num{1}$, car aucune puissance n’est réfléchie. Si rien n’est connecté à la prise de mesure ou si celle-ci est court-circuitée, le ROS est proche de l’infini (réflexion totale).

[question:EI206]