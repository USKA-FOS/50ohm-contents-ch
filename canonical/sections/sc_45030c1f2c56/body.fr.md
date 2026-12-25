<margin>
[picture:1019:e_frequenzabhängiger_widerstand:Dépendance en fréquence d’un condensateur et d’une bobine comparée à une résistance classique]
[picture:1020:e_herleitung_tiefpass:Dérivation du circuit passe-bas à partir d’un diviseur de tension]
</margin>

Dans les chapitres sur les condensateurs et les bobines, nous avons déjà appris que ces deux composants possèdent une résistance dépendante de la fréquence. La figure [ref:e_frequenzabhängiger_widerstand] montre qualitativement que la résistance d’une résistance ohmique est indépendante de la fréquence, tandis que la résistance d’un condensateur diminue hyperboliquement avec l’augmentation de la fréquence et que la résistance d’une bobine augmente linéairement avec l’augmentation de la fréquence.

À partir de ces composants, on peut construire des filtres passifs de fréquence, que nous allons maintenant examiner de plus près. Dans la première partie de ce chapitre, nous nous intéressons à des filtres simples, à savoir les passe-haut et passe-bas. Avec ces filtres, on peut supprimer des plages de fréquence indésirables au-dessus ou en dessous d’une fréquence de coupure. Dans la deuxième partie, nous nous consacrons ensuite à des filtres plus complexes, comme par exemple les passe-bande.

Nous commençons par la dérivation d'un filtre passe-bas en tant que *circuit RC*. Le point de départ à l'étape (1) est le circuit d'un diviseur de tension, tel qu'illustré dans la figure [ref:e_herleitung_tiefpass] et que nous avons déjà rencontré. Nous nous rappelons que pour un diviseur de tension, la relation suivante s'applique : 

$\frac{U_1}{U_2} = \frac{R_1}{R_2}$

Cela signifie par exemple : si la résistance $R_2$ est deux fois plus grande que la résistance $R_1$, alors la tension $U_2$ est également deux fois plus grande que la tension $U_1$.

À l'étape (2), nous remplaçons la résistance $R_2$ par le condensateur $C_1$. Ensuite, nous redessinons légèrement le circuit à l'étape (3) pour obtenir la représentation usuelle d'un filtre passe-bas.

---

Nous retenons : un passe-bas n'est au départ rien d'autre qu'un diviseur de tension. C'est pourquoi nous pouvons également le considérer exactement ainsi dans la suite. Dans la figure [ref:e_wiederstaende_tiefpass], les évolutions de la résistance en fonction de la fréquence sont à nouveau représentées. Considérons d'abord les basses fréquences : dans ce cas, la résistance du condensateur est grande, de sorte qu'une tension élevée est présente à la sortie. Si la fréquence augmente, la résistance du condensateur devient de plus en plus petite, et selon le principe du diviseur de tension, la tension de sortie diminue également.

De cette manière, on obtient l'évolution de la tension, comme elle est montrée dans la figure [ref:e_tiefpass_frequenzgang]. Ainsi, l'idée centrale du passe-bas est également expliquée : les hautes fréquences sont fortement atténuées, tandis que les basses fréquences traversent le filtre en grande partie sans entrave. Un exemple d'application d'un passe-bas est son utilisation derrière des amplificateurs d'émission, pour filtrer les harmoniques qui apparaissent à cause des distorsions.

<margin>
[picture:1021:e_wiederstaende_tiefpass:Comportement qualitatif de la résistance dans le diviseur de tension passe-bas]
[picture:1024:e_tiefpass_frequenzgang:Évolution qualitative de la tension $U_\text{A}$ au passe-bas]
</margin>

[question:ED208]
[question:ED201]

<indepth>
La *fréquence de coupure* ($f_\text{g}$) d'un passe-bas est la fréquence à laquelle le signal de sortie commence juste à être sensiblement affaibli. Elle marque donc la transition entre la bande de fréquences qui est transmise en grande partie sans entrave par le filtre, et la bande dans laquelle l'atténuation augmente nettement. Formellement, la fréquence de coupure est définie de telle sorte qu'à cette fréquence, la puissance de sortie est tombée à la moitié de la puissance d'entrée ($\qty{-3}{\dB}$). Comme la puissance est proportionnelle au carré de la tension, cela correspond à une diminution de la tension de sortie à environ $\qty{70}{\percent}$ de sa valeur d'origine ($\frac{1}{\sqrt{2}}$). En pratique, on reconnaît donc souvent la fréquence de coupure au point où la tension de sortie devient nettement plus petite et où la réponse en fréquence commence à « plonger ». En dessous de la fréquence de coupure, les basses fréquences sont transmises quasiment inchangées, au-dessus de la fréquence de coupure, les fréquences plus élevées sont de plus en plus atténuées.
</indepth>

---

Dans un passe-haut, en revanche, les basses fréquences sont fortement atténuées, tandis que les hautes fréquences traversent ce filtre presque sans atténuation. On y parvient en échangeant le condensateur et la résistance comme illustré dans la figure [ref:e_wiederstaende_hochpass]. La réponse en fréquence d'un passe-haut est présentée qualitativement dans la figure [ref:e_hochpass_frequenzgang]. Un exemple d'application d'un passe-haut est son utilisation dans un coupleur d'antenne, par exemple pour filtrer la bande des ondes courtes avant un récepteur VHF afin d'éviter les interférences dues à l'exploitation en ondes courtes.

<margin>
[picture:1025:e_wiederstaende_hochpass:Comportement qualitatif de la résistance dans le diviseur de tension passe-haut]
[picture:1022:e_hochpass_frequenzgang:Évolution qualitative de la tension $U_\text{A}$ sur le passe-haut]
</margin>

[question:ED211]
[question:ED202]

---

Les circuits RC simples ont l'inconvénient que leurs flancs dans la zone de coupure sont plutôt plats. De plus, l'impédance minimale d'un passe-bas RC est déterminée par la résistance $R$. Cependant, la résistance $R$ peut être remplacée par une bobine, qui se comporte de manière opposée à un condensateur en fonction de la fréquence. Il est donc naturel de combiner des bobines et des condensateurs pour créer des passe-haut et des passe-bas.
À *haute fréquence, la résistance de la bobine est élevée*, tandis que la résistance du condensateur est faible.
À *basse fréquence, la résistance de la bobine est faible*, tandis que la résistance du condensateur est élevée.
Selon le composant sur lequel la tension de sortie est mesurée, on obtient un passe-haut ou un passe-bas. En se rappelant que la résistance de la bobine $X_\text{L}$ est également élevée à haute fréquence, on peut rapidement identifier un circuit comme passe-haut ou passe-bas en regardant sur quel composant la tension de sortie est mesurée.

<tip>
Pour les circuits avec condensateur et bobine, la règle simple suivante s'applique également : si la branche supérieure du diviseur de tension contient un *H* droit – comme dans *H*aut (passe-haut), alors il s'agit d'un passe-haut. Si la branche supérieure contient une résistance ou une bobine, il s'agit d'un passe-bas.
[picture:1023:e_hochpass_tipp:Astuce pour mémoriser]
</tip>

[question:ED209]
[question:ED212]

---

Les questions suivantes portent sur une application pratique de nos filtres. Bien sûr, plusieurs composants dépendant de la fréquence peuvent être utilisés dans un circuit, de sorte que la transition dans la région de la fréquence de coupure devient plus raide. Les circuits utilisés dans les deux questions suivantes devraient maintenant être facilement reconnaissables grâce à l'astuce mentionnée.

[question:ED210]
[question:ED213] 

Un autre exemple pratique d’une chaîne de bobines et de condensateurs en tant que filtre est le duplexeur expliqué en marge. 

<indepth>
*Exemple pratique Duplexeur :* Les passe-haut et passe-bas passifs sont également utilisés dans les diviseurs de fréquence. Dans l’exemple ci-dessous, on voit un circuit pour un soi-disant duplexeur pour $\qty{2}{\meter}$ et $\qty{70}{\centi\meter}$. Celui-ci peut être utilisé pour, par exemple, connecter un appareil radio $\qty{2}{\meter}$ et un appareil radio $\qty{70}{\centi\meter}$ à une antenne double-bande commune. Inversement, on pourrait aussi utiliser des antennes séparées pour $\qty{2}{\meter}$ et $\qty{70}{\centi\meter}$ sur un appareil VHF/UHF double-bande, afin d’utiliser, par exemple, une antenne omnidirectionnelle pour la radio directe en $\qty{2}{\meter}$ et une antenne directionnelle pour la radio via relais en $\qty{70}{\centi\meter}$. 
Avant la sortie $\qty{2}{\meter}$, on voit un passe-bas, avant la sortie $\qty{70}{\centi\meter}$ un passe-haut – chacun combiné à partir de 5 composants dépendants de la fréquence. 
[picture:939:e_circuit_diplexer:Schéma $\qty{2}{\meter}$-/$\qty{70}{\centi\meter}$-Duplexeur]
[photo:171:e_example_diplexer:Exemple de montage]
</indepth>

<indepth>
*Deux termes similaires, mais qui signifient des choses différentes :*
  
Un *duplexeur* sépare ou combine différentes bandes de fréquences, comme décrit ci-dessus. 

Un *duplexeur* permet d'émettre et de recevoir simultanément sur la même antenne, bien que l'émetteur et le récepteur fonctionnent sur des fréquences proches, comme dans les relais FM. En Suisse, le [groupe UHF HB9UF](https://www.hb9uf.ch/), entre autres opérateurs, exploite de tels relais (en anglais *repeater*).

</indepth>

<indepth>
[photo:320:e_tiefpass_selbstbau:Filtre passe-bas auto-construit]
Les filtres mentionnés ci-dessus peuvent bien sûr être calculés et construits soi-même pour toutes les bandes de fréquences. Le recueil de formules contient les formules nécessaires, et il existe naturellement aussi de nombreuses propositions de construction et programmes de calcul. Les bobines requises peuvent souvent être facilement fabriquées soi-même. Pour de petites valeurs d'inductance, un petit stock de fil de cuivre émaillé de $\qty{0,8}{\milli\meter}$ suffit pour réaliser des bobines à air stables. Pour les grandes valeurs d'inductance, par exemple pour les bandes des ondes courtes, on utilise du fil de cuivre émaillé de $\qty{0,2}{\milli\meter}$ et un matériau de noyau avec les valeurs $A_\text{L}$ correspondantes, afin de pouvoir fabriquer soi-même les valeurs correctes à tout moment. Les dimensions nécessaires, les nombres de spires, etc., peuvent également être facilement obtenus via le recueil de formules, les propositions de construction ou les programmes de calcul.
</indepth>  

---

Nous avons maintenant découvert les circuits RC et LC simples comme filtres passe-haut et passe-bas. Cependant, à partir de condensateurs et de bobines, on peut réaliser d'autres types de filtres qui vont au-delà des simples passe-haut et passe-bas. Nous allons maintenant les examiner de plus près dans la deuxième partie, à savoir les *circuits oscillants*.

<margin>
[picture:1026:e_rp_schwingkreis:(a) Circuit résonant série (b) Circuit résonant parallèle]
</margin>

Dans les circuits résonants, la bobine et le condensateur sont disposés – selon l'effet de filtrage souhaité – de manière à présenter une résistance particulièrement élevée ou particulièrement faible à une certaine fréquence. Ainsi, les fréquences au-dessus ou en dessous de cette fréquence sont atténuées ou laissées passer de manière ciblée.

La disposition de la bobine et du condensateur peut se faire soit en série, soit en parallèle. On distingue ainsi les circuits résonants série (a) et les circuits résonants parallèle (b), comme illustré dans la figure [ref:e_rp_schwingkreis].

---

Si l'on connecte une bobine et un condensateur en parallèle et que l'on applique par exemple une impulsion rectangulaire à cet assemblage, celui-ci entre en oscillation. Le condensateur chargé a maintenant stocké de l'énergie dans le champ électrique, qui se dissipe cependant via la bobine. Le courant traversant la bobine crée un champ magnétique en son sein, ce qui oppose d'abord une résistance au passage du courant. Une fois le champ magnétique établi, le condensateur se décharge complètement. L'énergie est maintenant stockée dans le champ magnétique de la bobine. Mais comme le condensateur ne peut plus se décharger davantage ni maintenir un courant, le champ magnétique ne peut être maintenu. Le champ magnétique de la bobine se décharge et génère une tension dans le sens opposé. Cette tension charge maintenant le condensateur dans le sens opposé, jusqu'à ce que le champ magnétique dans la bobine soit dissipé et ne puisse plus opposer de résistance au champ électrique dans le condensateur. Le processus recommence ensuite.

<margin>
[include:applet_schwingkreis]
</margin>

---

C'est pourquoi on parle de circuit oscillant. La fréquence à laquelle ce circuit oscillant oscille est appelée fréquence de résonance ($f_0$). Elle est comparable à la fréquence de résonance d'un diapason mis en oscillation par un choc. À la résonance, les réactances de la bobine $X_\text{L}$ et du condensateur $X_\text{C}$ sont égales. De tels circuits oscillants peuvent être utilisés d'une part pour générer des oscillations, ce que nous examinerons plus en détail dans le chapitre sur les oscillateurs. D'autre part, ils peuvent également être utilisés comme filtres – et c'est précisément le sujet de ce chapitre.

<margin>
[picture:1037:e_rsk_frequenzgang:Réponse en fréquence qualitative d'un circuit oscillant série]
</margin>

---

Dans un *circuit résonant série* comme dans la figure [ref:e_rp_schwingkreis]a, l'impédance totale est la plus faible à la résonance. La figure [ref:e_rsk_frequenzgang] montre la réponse en fréquence. Pour les fréquences supérieures à la fréquence de résonance, la réactance de la bobine augmente, ce qui fait également augmenter l'impédance totale du circuit résonant série. La même chose se produit pour les fréquences inférieures à la fréquence de résonance, mais ici c'est la réactance du condensateur qui est élevée. Pour les circuits résonants série, l'impédance est donc la plus faible à la fréquence de résonance. En raison du montage en série, c'est le composant présentant la réactance la plus élevée qui détermine l'impédance du circuit résonant pour les fréquences éloignées de la fréquence de résonance.

<indepth>
La réponse en fréquence en amplitude d'un circuit résonant série composé d'une résistance, d'une bobine et d'un condensateur se calcule selon la formule suivante :
  
$Z = \sqrt{R^2+\left(X_\text{L} - X_\text{C}\right)^2}$
  
À la résonance, lorsque $X_\text{C}$ = $X_\text{L}$, seule la résistance $R$ subsiste. Dans le cas idéal, où $R=\qty{0}{\ohm}$, l'impédance totale est même nulle. Si nous substituons les valeurs de $X_\text{L}$ et $X_\text{C}$, nous obtenons :
  
$Z = \sqrt{R^2+\left(2\pi f \cdot L~-~\frac{1}{2\pi f \cdot C} \right)^2}$
  
Dans la formule, on peut très bien voir la réponse en fréquence de la figure [ref:e_rsk_frequenzgang] : si on fait tendre la fréquence vers $\qty{0}{\hertz}$, alors la part de la bobine disparaît et seul le condensateur agit. Si, au contraire, on fait tendre la fréquence vers l'infini, alors seule la bobine agit et la part du condensateur disparaît.
  
On peut même calculer la fréquence de résonance. Si $X_\text{L} = X_\text{C}$, on peut résoudre la formule pour $f$ :
  
$2\pi f \cdot L = \frac{1}{2\pi f \cdot C}$
  
On obtient ainsi la formule : 
  
$f_0 = \frac{1}{2\pi \sqrt{L\cdot C}}$
  
La dérivation exacte des formules peut être consultée par exemple sur [Wikipedia](https://de.wikipedia.org/wiki/Schwingkreis). Il convient de mentionner ici que toutes les réponses en fréquence sont tracées qualitativement et peuvent apparaître légèrement différentes dans la réalité.
</indepth>

[question:ED205]

---

Si l'on assemble un condensateur et une bobine en un *circuit oscillant parallèle*, comme dans la figure [ref:e_rp_schwingkreis]b, le comportement est exactement inverse : la résistance *$Z$* est très élevée à la fréquence de résonance, cf. figure [ref:e_psk_frequenzgang]. Cependant, pour les fréquences supérieures à la fréquence de résonance, le condensateur présente une faible résistance, de sorte que la résistance de ce circuit oscillant diminue. Pour les fréquences inférieures à la fréquence de résonance, c'est la bobine qui présente une faible résistance, de sorte que la résistance du circuit oscillant diminue également aux fréquences plus basses.
Pour les circuits oscillants parallèles, la résistance est donc la plus élevée à la fréquence de résonance. Pour les fréquences éloignées de la fréquence de résonance, c'est le composant ayant la résistance la plus faible qui détermine l'impédance du circuit oscillant parallèle.

<margin>
[picture:1036:e_psk_frequenzgang:Réponse en fréquence qualitative d'un circuit oscillant parallèle]
</margin>

[question:ED206] 
[question:ED207]

% TODO ////

Selon la manière dont les circuits résonants parallèles et série sont utilisés dans le chemin du signal, il est possible d'atténuer ou de filtrer des plages de fréquences. Pour cela, nous voulons à nouveau utiliser notre approche du diviseur de tension.

---

Commençons d'abord par les circuits pour les *bandes bloquantes*. Il existe deux possibilités de les construire comme diviseur de tension : premièrement le *circuit bouchon* (cf. figure [ref:e_saugkreis]) et deuxièmement le *circuit bouchon* (cf. figure [ref:e_sperrkreis]). Les figures montrent respectivement la résistance dépendante de la fréquence ainsi que la tension de sortie. À l'aide de nos règles connues sur le diviseur de tension, ces relations peuvent être dérivées et comprises de manière tout à fait analogique aux circuits RC traités précédemment. Parce que les circuits résonants parallèles ont une résistance élevée à la résonance, ils peuvent être bien utilisés comme circuit bouchon en série dans le chemin du signal. Ou on utilise la faible résistance de résonance d'un circuit résonant série en parallèle avec le chemin du signal comme circuit bouchon. Mais souvent, les deux sont également utilisés en combinaison. Une application pour les bandes bloquantes est par exemple la suppression de plages de fréquences individuelles, par exemple lorsqu'un émetteur radio FM proche perturbe la réception.

[question:ED204]
[question:ED214] 
[question:ED215]

<margin>
[picture:1038:e_saugkreis:Caractéristiques fréquentielles qualitatives d'un circuit absorbeur]
[picture:1040:e_sperrkreis:Caractéristiques fréquentielles qualitatives d'un circuit réjecteur]
</margin>

---

La deuxième catégorie de *circuits* que l'on peut développer à partir de circuits résonants sont les *passe-bandes*. Là aussi, il existe deux possibilités de les construire comme diviseurs de tension : premièrement le *circuit passe-haut* (voir figure [ref:e_leitkreis]) et deuxièmement le *passe-bande* (voir figure [ref:e_bandpass]). Ici aussi, la dérivation se fait comme d'habitude via le comportement d'un diviseur de tension. Pour un passe-bande, on place des circuits résonants parallèles en parallèle avec le trajet du signal, car ceux-ci présentent une faible résistance pour les fréquences éloignées de la résonance et les « court-circuitent » pour ainsi dire. Un circuit résonant série placé en série dans le trajet du signal provoque une atténuation supplémentaire en dehors de la résonance, tandis qu'il présente une faible résistance à la fréquence souhaitée.

[question:ED203]

<margin>
[picture:1039:e_leitkreis:Caractéristiques fréquentielles qualitatives d'un circuit oscillant]
[picture:1041:e_bandpass:Caractéristiques fréquentielles qualitatives d'un filtre passe-bande]
</margin>

Un exemple d'application évident pour les filtres passe-bande est leur utilisation dans les récepteurs, lorsqu'un préfiltrage de certaines bandes de fréquence est nécessaire. Dans ce cas, on utilise un filtre qui ne laisse passer qu'une bande de fréquence souhaitée, tandis que toutes les autres fréquences sont atténuées. De tels filtres passe-bande se trouvent donc dans presque tous les récepteurs, souvent même séparément pour chaque bande d'ondes courtes. Conçus pour des puissances correspondamment élevées, les filtres passe-bande sont également utilisés en fonctionnement en émission, par exemple lors de concours communs ou de journées sur le terrain, pour minimiser les interférences mutuelles entre stations voisines.

Pour construire des filtres passe-bande et des filtres coupe-bande, on peut donc utiliser à la fois des circuits oscillants série et parallèle. Il est crucial de tenir compte du comportement des circuits oscillants respectifs en cas de résonance. En fonction de leur comportement, ceux-ci peuvent être placés en série dans ou en parallèle sur le trajet du signal – éventuellement même combinés plusieurs fois entre eux.

Dans les filtres, seuls certains types de condensateurs appropriés peuvent être utilisés.
Les condensateurs électrolytiques ne conviennent pas aux circuits haute fréquence, par exemple, car leur capacité dépend fortement de la fréquence d'une part, et d'autre part parce qu'ils présentent une résistance interne élevée à haute fréquence. Les condensateurs à film, en revanche, ne conviennent pas car, en raison de leurs enroulements (inductance propre), ils sont particulièrement dépendants de la fréquence à partir des ondes courtes et ont un faible facteur de qualité.
Les condensateurs céramiques, par contre, ont seulement de petites pertes et la capacité dépend peu de la fréquence et de la température. De plus, ceux-ci sont également faciles à obtenir pour des tensions élevées.
Les condensateurs constitués de plaques et d'air comme isolant, que l'on rencontre le plus souvent sous forme de condensateurs variables, sont également appropriés. Pour les hautes tensions, les condensateurs variables sont également utilisés dans les coupleurs d'antenne.

[question:ED216]
