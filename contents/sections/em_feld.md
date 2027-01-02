Jusqu'à présent, nous avions considéré les champs électriques et magnétiques pour le cas où les champs ne varient pas dans le temps. En technique radio, de tels champs sont en réalité peu intéressants, car nous nous occupons de tensions et de courants qui varient dans le temps. De même, les champs électriques et magnétiques générés sont variables dans le temps.

<margin>
[picture:885:e_vertikalantenne_em:Champ électrique et magnétique sur une antenne]
</margin>

Des effets supplémentaires apparaissent alors. Dès 1831, Michael Faraday découvrit qu'un champ magnétique variable dans le temps génère une tension électrique dans un conducteur voisin. Cet effet appelé *induction* est utilisé par exemple dans le transformateur : un courant variable dans le temps (par exemple sinusoïdal) dans l'enroulement primaire génère un champ magnétique variable dans le temps, qui à son tour induit une tension dans l'enroulement secondaire.

Pour comprendre qu'inversement la variation d'un champ électrique conduit à un champ magnétique, imaginons un condensateur à plaques dont les plaques forment un circuit avec une source de tension externe. Si nous modifions le champ électrique à l'intérieur du condensateur, des charges doivent être déplacées dans le circuit extérieur. Des porteurs de charges en mouvement constituent un courant électrique. Celui-ci génère à son tour un champ magnétique autour du conducteur.

Bien que les modèles avec conducteurs électriques soient intuitifs pour nous, il est très important de comprendre que ces conducteurs ne sont pas nécessaires. Les champs magnétiques et électriques existent également en dehors des conducteurs, même dans le vide. Ici aussi, un champ magnétique variable dans le temps génère un champ électrique variable dans le temps. Ce champ variable dans le temps conduit à son tour à un champ magnétique variable dans le temps. *Les champs magnétiques variables dans le temps et les champs électriques variables dans le temps sont donc toujours couplés.* C'est pourquoi nous parlons aussi de *champ électromagnétique*. En résumé : une onde électromagnétique, qui peut se propager librement dans l'espace, repose sur l'interaction entre champs magnétiques et électriques variables dans le temps.

[question:EB302]

Comme décrit ci-dessus, des tensions et courants constants dans le temps ne peuvent pas générer de champ électromagnétique. Pour cela, nous avons besoin d'un courant variable dans le temps dans un conducteur.

[question:EB301]

<indepth>
Le champ magnétique et le champ électrique sont en réalité décrits par des *vecteurs*, c'est-à-dire par des grandeurs qui ont une direction dans l'espace. Mathématiquement, on peut montrer que dans le *champ lointain*, c'est-à-dire suffisamment loin de l'antenne, les vecteurs des deux champs doivent être perpendiculaires l'un à l'autre. La direction de propagation de l'onde électromagnétique (c'est-à-dire de notre signal radio...) est à son tour perpendiculaire à la fois au champ électrique et au champ magnétique.

[picture:886:e_emfeld_ausbreitung:Propagation de l'onde électromagnétique]

Les relations décrites sont exprimées mathématiquement par les *équations de Maxwell*, d'après James Clerk Maxwell, qui les a élaborées entre 1861 et 1864 à partir d'observations d'autres physiciens. Il en est venu à la conclusion que les champs magnétiques et électriques doivent être couplés :

1. $\vec{\nabla} \cdot \vec{E} =\frac{\rho}{\varepsilon_{0}}$
2. $\vec{\nabla} \cdot \vec{B} = 0$
3. $\vec{\nabla} \times \vec{E} = -\frac{\partial\vec{B}}{\partial t}$
4. $\vec{\nabla } \times \vec{B} =\mu_0 (\vec{j} +\varepsilon_0 \frac{\partial\vec{E}}{\partial t})$

L'équation (3) montre qu'un champ magnétique variable dans le temps génère un champ électrique. Ce champ électrique variable dans le temps contribue à son tour, selon l'équation (4) via le courant de déplacement, à la génération d'un champ magnétique. Ces relations vont bien au-delà de ce qu'il faut savoir en radioamateurisme.

L'existence du champ électromagnétique n'a cependant été prouvée expérimentalement que plus de vingt ans plus tard (1886) par Heinrich Hertz.
</indepth>

<indepth>
Puisque les équations de Maxwell sont présentées dans l'approfondissement ci-dessus, la symbolique spécifique doit être expliquée ici :

L'*opérateur nabla* ∇ est un outil mathématique qui décrit comment un champ (par exemple un champ électrique ou magnétique) varie d'une position à l'autre. Selon la façon dont il est utilisé, il indique où les lignes de champ naissent ou se terminent, ou si elles tournent autour d'un point.

Le point ⋅ signifie *divergence*. Elle décrit si, en un point, des lignes de champ naissent ou disparaissent.

La croix × signifie *rotation*. Elle décrit à quel point un champ « tourbillonne ».

Il est à noter que la compréhension et l'application des équations de Maxwell vont bien au-delà des connaissances requises pour l'examen. Mais c'est quelque chose de si fondamental en électrotechnique qu'on devrait au moins en avoir entendu parler une fois.
</indepth>

Comme illustré dans les figures [ref:e_vertikalantenne_em] et [ref:e_emfeld_ausbreitung], la composante magnétique du champ dans le champ lointain (loin de l'antenne) est toujours perpendiculaire à la composante électrique du champ.

[question:EB303]

Les composantes magnétique et électrique du champ, perpendiculaires l'une à l'autre dans le champ lointain, déterminent également la direction de propagation $S$, comme illustré dans la figure [ref:e_vertikalantenne_em] : elle est à son tour perpendiculaire aux deux. On peut se représenter cela comme le champ magnétique et le champ électrique définissant un plan, sur lequel la direction de propagation est perpendiculaire.

[question:EB304]
