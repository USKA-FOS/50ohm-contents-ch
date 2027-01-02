Une technique connue depuis des décennies trouve depuis quelque temps une application accrue en radioamateurisme : la *modulation polaire* [index:Polarmodulation].

Il n'y a pas de question d'examen sur ce sujet. Mais la modulation polaire est une technique passionnante qui sera de plus en plus utilisée dans les équipements radioamateurs à l'avenir. Elle est donc brièvement présentée ici, comme un regard au-delà des sentiers battus. Ceux qui souhaitent apprendre uniquement la matière de l'examen peuvent passer ce sujet sans problème.

La modulation polaire est basée sur l'observation de ce qui se passe lorsque l'on zoome temporellement sur un signal quelconque de bande passante relativement étroite : la forme d'onde individuelle ressemble à une onde sinusoïdale.

Cette onde sinusoïdale est définie par quelques nombres, à savoir la fréquence, la phase et l'amplitude. La fréquence et la phase étant couplées : si l'on commence avec une fréquence fondamentale donnée, mais que l'on décale à chaque forme d'onde la phase toujours dans la même direction, on aboutit à une autre fréquence, décalée.

De ces réflexions découle la technique de la *modulation polaire*. Elle permet de générer des signaux quelconques de bande passante relativement étroite, par exemple des signaux BLU. Pour cela, il suffit que, à partir d'une fréquence fondamentale, la phase et l'amplitude du signal soient simultanément contrôlables.

La figure [ref:polar_modulator] montre le schéma bloc avec lequel cette idée est généralement mise en œuvre aujourd'hui. Les deux composantes du signal $I(t)$ et $Q(t)$ (comme décrites dans la section
[sec:iq_verfahren]) sont converties en amplitude instantanée $A(t)$ et phase instantanée $\varphi(t)$ :

$A(t)=\sqrt{I^2(t)+Q^2(t)}$

$\varphi(t)=\operatorname{atan2}\left(Q(t),I(t)\right)$

L'information de phase $\varphi(t)$ module ensuite une porteuse HF avec initialement une amplitude constante. Le signal résultant, toujours d'amplitude constante, contient déjà toute l'information de phase. Il peut être amplifié par un étage final particulièrement efficace, par exemple un amplificateur de classe E. De tels étages finaux atteignent en pratique souvent des rendements supérieurs à $\qtyrange{80}{90}{\percent}$.

Mais comment la modulation d'amplitude intervient-elle ? Il suffit de manipuler la tension d'alimentation de l'étage final en conséquence. L'information d'amplitude $A(t)$ lui est appliquée via un amplificateur d'enveloppe. Ainsi, l'amplitude de sortie varie selon l'amplitude nécessaire à l'instant, ce qui donne l'enveloppe souhaitée. En sortie, on retrouve le signal complet modulé en amplitude et en phase :

$s(t)=A(t)\cos\left(\omega_\mathrm{T}t+\varphi(t)\right)$

Pour que le signal reste le moins déformé possible, les chemins d'amplitude et de phase doivent être parfaitement synchronisés dans le temps.

Pour l'amplificateur d'enveloppe, un amplificateur BF relativement lent suffit. La bande de fréquences qu'il doit couvrir dépend de la bande passante du signal à générer. Pour maintenir un rendement élevé, on utilise généralement la technologie des alimentations à découpage (amplificateur BF de classe D).

Grâce au haut rendement, peu de puissance électrique est convertie en chaleur. Cela économise de l'énergie, réduit les besoins de refroidissement et permet des émetteurs-récepteurs plus petits et plus légers sans gros radiateurs métalliques et avec des transistors d'étage final moins chers. La modulation polaire convient particulièrement aux émetteurs-récepteurs QRP alimentés par batterie, mais elle est également utilisée dans des émetteurs-récepteurs commerciaux plus puissants.

<indepth>
En radioamateurisme, la technique a été utilisée pour la première fois dans les années 1970 sous le nom de « HELAPS » sur le satellite AO-7. À l'époque, tout était réalisé avec des moyens analogiques. Aujourd'hui, l'amplificateur d'enveloppe et l'étage final sont encore classiquement analogiques, le reste du travail étant pris en charge par des algorithmes SDR. Des CPU puissants, qui exécutent sans problème les tâches requises, sont aujourd'hui moins chers qu'une pizza.
</indepth>

<margin>
[picture:1117:polar_modulator:Schéma bloc d'un modulateur polaire]
</margin>
