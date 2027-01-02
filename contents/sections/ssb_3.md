Pour réduire la bande passante maximale d'un signal BLU émis et utiliser efficacement le spectre de fréquences disponible, la bande passante de modulation BF maximale d'un signal BLU ne devrait pas dépasser $\qty{2,7}{\kilo\hertz}$. Cela permet, pour un fonctionnement sans interférence, un espacement minimal entre signaux BLU de $\qty{3}{\kilo\hertz}$.

[question:AE208]
[question:AE209]

Si un signal BLU est surmodulé dans le modulateur de l'émetteur, des distorsions se produisent, entraînant des émissions parasites. Ces émissions parasites sont communément appelées « splatter » et peuvent perturber les émissions voisines, car dans ce cas la bande passante du signal émis dépasse les $\qty{2,7}{\kilo\hertz}$ requis.
[question:AE205]

La parole de chaque personne possède un spectre de fréquences individuel. Pour une intelligibilité optimale lors des émissions BLU, les fréquences vocales dans la gamme supérieure doivent être accentuées et celles dans les gammes de fréquences plus basses atténuées. Un égaliseur dans l'amplificateur de microphone de l'émetteur sert à cela, permettant un réglage individuel de la réponse en fréquence du signal de modulation. Ainsi, la réponse en fréquence du microphone est optimisée pour chaque opérateur.
[question:AE213]

---

Pour évaluer la qualité et la linéarité de la forme d'enveloppe d'un émetteur BLU, un signal à deux tons peut être utilisé pour moduler l'émetteur BLU. L'émetteur BLU est alors modulé par un signal BF composé de deux fréquences BF superposées. Une fréquence BF ne doit pas être un multiple entier de l'autre. La superposition crée des maxima et des minima (passages par zéro) du signal HF émis. Pour la modulation, on peut utiliser par exemple un ton de $\qty{700}{\hertz}$ et un de $\qty{1200}{\hertz}$. Il en résulte, lors de la mesure du signal HF à l'aide d'un oscilloscope (sur une résistance de charge), un battement HF de $\qty{500}{\hertz}$, qui idéalement devrait être sinusoïdal. Le signal à deux tons permet également de mesurer la puissance d’enveloppe (PEP) d'un émetteur BLU en affichant la forme d'onde sur l'oscilloscope.

[question:AI304]

<margin>
[picture:1092:a_ssb_zweiton:Signal à deux tons pour l'évaluation de la forme d'enveloppe d'un émetteur BLU]
</margin>

La figure [ref:a_ssb_zweiton] montre en 1. un signal à un seul ton, c'est-à-dire un simple ton BF sinusoïdal. En 2. et 3. est représentée la façon dont ce signal à un ton est converti en HF pour la MA et la BLU, respectivement. Le signal BLU en 3. consiste en une seule composante HF d'amplitude constante et apparaît ainsi comme une porteuse HF non modulée sur une fréquence décalée par rapport à la porteuse supprimée. Cependant, un tel signal à un seul ton ne permet qu'une évaluation limitée de la qualité et de la linéarité d'un émetteur BLU ; en particulier, aucun produit d'intermodulation significatif entre plusieurs signaux utiles n'apparaît.

En 4. on voit un signal utile à deux tons, résultant de la superposition de deux sinusoïdes de $\qty{700}{\hertz}$ et $\qty{1200}{\hertz}$. En 5. et 6. est montrée la façon dont ce signal à deux tons est converti en HF pour la MA et la BLU, respectivement. Avec le signal BLU à deux tons en 6., deux composantes HF apparaissent, espacées de $\qty{500}{\hertz}$. Leur superposition crée un battement périodique de l'enveloppe HF avec la fréquence de différence de $\qty{500}{\hertz}$. Cette enveloppe permet la mesure de la puissance d’enveloppe de crête (PEP) et sert simultanément à évaluer la linéarité de l'émetteur, car les non-linéarités entraînent des produits d'intermodulation supplémentaires dans le spectre.

[question:AE207]

Pour les tâches suivantes, la puissance de sortie de l'émetteur doit être déterminée comme puissance d’enveloppe de crête (PEP). La PEP décrit la puissance effective que l'émetteur délivre pendant le pic de l'enveloppe de modulation. Elle ne se réfère donc pas à la puissance moyenne sur toute la modulation, mais à la valeur de puissance au maximum de l'enveloppe, comme illustré dans la figure [ref:a_pep_hüllkurve]. La tension crête pour le calcul de la puissance effective peut être lue sur l'oscillogramme. Il faut alors faire attention au rapport de la sonde.

<margin>
[picture:875:a_pep_hüllkurve:Enveloppe de modulation pour le calcul de puissance]
</margin>

% Sonde 1:1 PEP
[question:AI305]

% Sonde 10:1 PEP
[question:AI306]