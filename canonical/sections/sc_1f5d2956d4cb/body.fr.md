Dans la section [sec:oszilloskop_1], nous avons appris qu'un oscilloscope représente l'évolution temporelle des tensions. Nous pouvons donc vérifier les formes de signaux avec un oscilloscope.

[question:AI301]

<margin>
[picture:1005:a_impulsbreite:Détermination de la largeur d'impulsion d'un signal rectangulaire non idéal]
</margin>

---

Outre les tensions alternatives sinusoïdales, les tensions rectangulaires apparaissent également avec la technologie numérique. Cependant, une évolution de tension parfaitement rectangulaire ne peut pas exister. Les flancs sont toujours un peu inclinés ou déformés. Le temps entre la montée et la descente d'un rectangle, que l'on appelle largeur d'impulsion ou durée d'impulsion, est donc toujours mesuré à mi-hauteur, c'est-à-dire à 50 % de la tension. Cela garantit que pour le même signal, tout le monde obtient le même résultat de mesure.

<indepth>
La raison de ces déformations sont les capacités et inductances inévitables dans les câbles et les composants, qui agissent comme des filtres et atténuent les composantes haute fréquence d'un signal rectangulaire.
</indepth>

[question:AI303]
[question:AI307]

Les oscilloscopes peuvent représenter des signaux avec des fréquences et des formes très variées. Pour que ces signaux apparaissent de manière stable sur l'écran, les oscilloscopes possèdent un dispositif dit de déclenchement (anglais trigger = « déclencher »). L'appareil surveille en continu le signal d'entrée et démarre l'acquisition exactement lorsqu'une condition préalablement définie est remplie – par exemple, lorsque le signal dépasse une certaine tension, la tension de déclenchement. À partir de ce moment commence l'échantillonnage et la mémorisation des valeurs mesurées, qui sont ensuite représentées sous forme de courbe sur l'écran.

Grâce à cette procédure, chaque représentation commence toujours au même état du signal, de sorte que les signaux périodiques comme les oscillations sinusoïdales ou les impulsions rectangulaires semblent figés et sont clairement reconnaissables. Les oscilloscopes numériques peuvent en outre afficher des images uniques, c'est-à-dire « figer » l'écran. Cela facilite l'analyse des signaux non périodiques. La touche prévue à cet effet est généralement marquée SINGLE. De plus, plusieurs mesures peuvent être superposées pour rendre visibles, par exemple, les fluctuations temporelles d'un signal (anglais jitter).

[question:AI302]

%<indepth>
%La figure [ref:a_oszilloskop_einzelbild] montre une image unique de l'enregistrement musical de la figure [ref:a_oszilloskop_ueberlagerung]. Elle a été photographiée sur un ancien oscilloscope qui fonctionne principalement de manière analogique et possède en plus une petite mémoire numérique.
%[photo:222:a_oszilloskop_einzelbild:Image unique d'un enregistrement musical]
%</indepth>

Tout câble ne convient pas aux signaux haute fréquence – cela vaut aussi pour la connexion entre l'objet de mesure et l'oscilloscope. Pour cela, on utilise généralement des sondes de mesure. Elles établissent la connexion et veillent à ce que le signal soit transmis le plus fidèlement possible, sans trop charger le circuit. Pour cela, elles réduisent la tension de signal (par exemple dans un rapport 10:1), adaptent la résistance et la capacité et contiennent souvent une compensation pour les hautes fréquences.

Une sonde de mesure est constituée d'un boîtier en forme de poignée, comparable à un stylo à bille. À son extrémité, différents crochets ou aiguilles peuvent être fixés pour contacter le point de mesure. La connexion de masse se fait via une pince crocodile (voir figure [ref:a_oszilloskop_messung]). La figure [ref:a_oszilloskop_tastkoepfe] montre trois exemples de telles sondes. Les modèles de haute qualité sont donc chers, car ils doivent offrir de grandes largeurs de bande, une distorsion minimale du signal et une mécanique précise.

<margin>
[photo:224:a_oszilloskop_messung:Mesure avec une sonde de mesure. Entre les diodes D1 et D2, on voit la pointe de test et plus à gauche la pince crocodile pour la connexion de masse.]
</margin>

<margin>
[photo:223:a_oszilloskop_tastkoepfe:Sondes de mesure avec différentes pointes de test. Les pinces crocodiles ont été retirées pour cette prise de vue.]
</margin>

Les sondes de mesure les plus simples relient directement la pointe de test à l'entrée de mesure. On parle de sondes 1:1, car la tension présente à la pointe arrive inchangée à l'oscilloscope. Les sondes pour hautes fréquences sont construites de manière plus élaborée. Elles divisent la tension d'entrée en une valeur plus petite, souvent un dixième. Si l'on mesure une tension de 10 volts avec une telle sonde 10:1, 1 volt est affiché sur l'écran.

<indepth>
Sur certains oscilloscopes, on peut régler le rapport de division de la sonde. Alors, la tension réelle est affichée sur l'écran. Les sondes passives 10:1 contiennent entre autres une résistance de $\qty{9}{\mega\ohm}$ qui se trouve dans le chemin du signal. Les oscilloscopes ont généralement une résistance interne de $\qty{1}{\mega\ohm}$. Cela donne un diviseur de tension 10:1. De plus, un petit condensateur variable est présent dans la sonde ou dans le connecteur. Il sert à adapter la capacité de la sonde et du câble à l'entrée de mesure et est réglé de manière à ce qu'un signal rectangulaire apparaisse le plus fidèlement possible sur l'écran. Outre les sondes passives décrites ici, il existe plusieurs autres variantes. Il y a par exemple des sondes avec un câble coaxial adapté de $\qty{50}{\ohm}$. Elles sont particulièrement adaptées aux très hautes fréquences, mais n'ont qu'une résistance interne relativement faible. Les versions actives résolvent ce problème en amplifiant le signal directement dans la sonde.
</indepth>
