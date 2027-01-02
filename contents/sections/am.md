Dans la modulation d'amplitude (AM), un signal de modulation, par exemple un signal vocal, est modulé sur la porteuse en modifiant son amplitude. La fréquence de la porteuse n'est pas affectée en AM, elle reste inchangée.

Nous avons déjà rencontré le cas le plus simple et en même temps le plus extrême avec la transmission de signaux Morse par ondes entretenues (CW). L'activation et la désactivation de la porteuse au rythme de la manipulation de la touche Morse peut également être décrite comme une alternance entre une amplitude minimale et maximale.

Pour moduler un signal vocal à l'aide de l'AM, la plage entre l'amplitude minimale et maximale est également utilisée. Dans le diagramme en cascade de la figure [ref:n_Wasserfall0], nous voyons un signal vocal modulé en amplitude. On peut clairement distinguer au centre la porteuse sous la forme d'une ligne fine à fréquence constante. Cependant, on voit aussi quelque chose à gauche et à droite de la porteuse, bien que la fréquence de la porteuse n'ait pas du tout été influencée !

<margin>
[picture:716:n_Wasserfall0:Signal d'un émetteur radio AM (voix / musique)]
</margin>

Cet effet inattendu se produit parce que la modification de l'amplitude change la forme de la porteuse et qu'elle ne correspond plus à une oscillation sinusoïdale pure. Nous désignons les fréquences supplémentaires comme *bandes latérales*. C'est dans celles-ci que se trouve l'information transmise, par exemple la parole. Dans la figure [ref:n_seitenband], nous voyons une représentation symbolique habituelle de l'AM avec la porteuse au centre et les deux bandes latérales à gauche et à droite.

<margin>
[picture:476:n_seitenband:Représentation symbolique d'un signal modulé en amplitude avec porteuse et bandes latérales]
</margin>

<webindepth>
*Pourquoi des fréquences supplémentaires apparaissent-elles à côté de la porteuse en AM ?* Cela peut s'expliquer si l'on comprend ce qui est exactement représenté dans un spectre d’amplitude ou un diagramme en cascade : il indique pour chaque fréquence l'amplitude. Plus précisément, nous devons dire : il indique pour toutes les oscillations sinusoïdales possibles de différentes fréquences l'amplitude de chacune. Si l'affichage, par exemple, réagit à $\qty{144,3}{\mega\hertz}$, alors une oscillation sinusoïdale pure avec une fréquence de $\qty{144,3}{\mega\hertz}$ est mesurée. Mais si l'affichage réagit simultanément, par exemple, à $\qty{144,300}{\mega\hertz}$ et à $\qty{144,301}{\mega\hertz}$, alors deux oscillations sinusoïdales ont été mesurées.

Examinons à nouveau l'émission AM dans le diagramme en cascade avec cette connaissance. Nous pouvons maintenant voir que de nombreuses fréquences différentes entre $\qty{144,250}{\mega\hertz}$ et $\qty{144,350}{\mega\hertz}$ apparaissent avec des amplitudes différentes. Ainsi, de nombreuses oscillations sinusoïdales différentes sont mesurables simultanément.

[picture:738:n_seitenband_frequenzen_einzeln:Plusieurs oscillations sinusoïdales de fréquences différentes]

La question demeure de savoir pourquoi, à partir d'une seule oscillation sinusoïdale que l'on déforme par modulation, plusieurs oscillations sinusoïdales apparaissent soudainement. Pour y répondre, examinons le chemin inverse. Si l'on a plusieurs oscillations sinusoïdales de fréquences différentes et qu'on les additionne, une oscillation « déformée » se forme !

[picture:739:n_seitenband_frequenzen_addiert:Somme de plusieurs oscillations sinusoïdales de fréquences différentes]

Ce sont simplement deux points de vue différents. On peut soit la considérer comme une oscillation déformée, soit comme la somme de plusieurs oscillations sinusoïdales. Et c'est la raison pour laquelle la modification de l'amplitude d'une porteuse conduit à voir d'autres fréquences à côté de la porteuse dans le diagramme en cascade.
</webindepth>

[question:NE202]
[question:NE206]

Au fait, la bande passante occupée par l'AM est le double de la fréquence la plus élevée du signal de modulation. Dans notre exemple de la section précédente, la fréquence la plus élevée était de $\qty{2700}{\hertz}$. En conséquence, ce signal occuperait une bande passante de $\qty{5400}{\hertz}$ en tant qu'émission AM.
