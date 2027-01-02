Les oscillateurs sont l'un des éléments de circuit les plus importants en radioamateurisme. Ils sont pour ainsi dire le cœur de chaque émetteur-récepteur. Les oscillateurs servent à la génération d'oscillations haute fréquence dans les émetteurs et les récepteurs.

L'élément central d'un oscillateur est un composant amplificateur dont le *signal de sortie est réinjecté sur son entrée*.

Pour qu'un oscillateur puisse générer des oscillations non amorties, *deux conditions fondamentales* doivent être remplies.
D'une part, le *signal de sortie doit être réinjecté en phase sur le point d'entrée du circuit*.
D'autre part, l'*amplitude du signal réinjecté doit avoir au moins la même grandeur* que celle du signal d'entrée. On dit aussi que le *gain de boucle doit être supérieur à 1* pour qu'une auto-excitation soit possible, ce qui maintient l'oscillation.

[question:AD613]

<margin>
[picture:760:a_oszillator_schaltungen_oszillator:Circuit d'un oscillateur à rétroaction capacitive]  
</margin>

Le circuit représenté dans la figure [ref:a_oszillator_schaltungen_oszillator] représente un oscillateur à trois points à rétroaction capacitive. Le signal de sortie est réinjecté de l'émetteur du circuit sur la base du transistor via un diviseur de tension capacitif. La fréquence de l'oscillateur est principalement déterminée par le circuit oscillant dans la base (constitué d'une bobine et d'un condensateur ajustable) ainsi que par le diviseur de tension capacitif connecté en parallèle au circuit oscillant.
Ce circuit est un oscillateur en montage à collecteur commun, car le collecteur est à la masse en alternatif.

Le nom *oscillateur à trois points* vient du fait que le transistor est connecté au circuit oscillant en trois points. Dans ce circuit, ce sont les trois points du diviseur de tension capacitif : en haut la base (via un condensateur de couplage), au milieu l'émetteur et en bas, via la masse en alternatif, le collecteur.

[question:AD614]
[question:AD616]

Pour augmenter la stabilité en fréquence d'un oscillateur, son composant déterminant la fréquence (circuit oscillant) peut être remplacé par un quartz. Les quartz peuvent être excités pour osciller à leur fréquence fondamentale ainsi qu'à leurs fréquences harmoniques (harmoniques/surharmoniques). Cependant, pour qu'un quartz puisse fonctionner sur une harmonique, l'amplificateur doit être conçu de manière sélective en fréquence (par exemple en utilisant un circuit oscillant). S'il n'est pas présent, on peut en déduire que le quartz fonctionne à sa fréquence fondamentale (voir figure [ref:a_oszillator_schaltungen_quarzoszillator]).

<margin>
[picture:497:a_oszillator_schaltungen_quarzoszillator:Circuit d'un oscillateur à quartz en montage à collecteur commun avec fonctionnement du quartz à la fréquence fondamentale]  
</margin>

[question:AD617]

Le signal de l'oscillateur doit toujours être découplé au point le plus basse impédance d'un oscillateur, afin de le charger le moins possible. Dans un montage à collecteur commun, c'est l'émetteur du transistor.

[question:AD610]

Un oscillateur doit toujours être suivi d'une soi-disant étage tampon, qui assure que l'oscillateur est découplé des autres parties du circuit et que sa fréquence n'est pas influencée par la charge de la sortie. Un étage tampon est généralement conçu en montage à collecteur commun (émetteur suiveur) et possède une haute impédance d'entrée, qui ne charge l'oscillateur que minimalement. À sa sortie, le signal de l'oscillateur peut ensuite être traité avec une basse impédance.

Les mesures sur les oscillateurs doivent toujours être effectuées après l'étage tampon, car sinon l'oscillateur est chargé par des capacités parasites et sa fréquence est ainsi influencée.

[question:AD615]
[question:AD619]
[question:AD618]










