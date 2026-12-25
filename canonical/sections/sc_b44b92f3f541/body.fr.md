Examinons d’abord la structure d’un récepteur. Dans la figure [ref:aufbau_empfaenger_blockdiagramm], pour simplifier, nous n’entrons pas au niveau des composants individuels, mais considérons des blocs ayant une fonction spécifique. Cette représentation s’appelle un diagramme en blocs. Elle sert en électrotechnique à présenter des appareils complexes dans une vue d’ensemble simplifiée. Pour cela, on omet les détails qui ne sont pas nécessaires à la compréhension de l’appareil entier.

<margin>
[picture:736:aufbau_empfaenger_blockdiagramm:Diagramme en blocs d’un récepteur simple]
</margin>

<indepth>
Le récepteur représenté ici est appelé récepteur à amplification directe. Le nom vient du fait que le signal capté par l’antenne n’est pas modifié en fréquence jusqu’au démodulateur.
</indepth>

---

Examinons en détail les différents blocs du récepteur, de gauche à droite :

1. Antenne : L’antenne capte une multitude d’ondes radio et les transmet sous forme d’oscillations électriques.
2. Filtre passe-bande : Pour extraire le signal souhaité, un filtre passe-bande suit. Il ne laisse passer que la bande de fréquences désirée et bloque toutes les autres fréquences indésirables.
3. Amplificateur HF : Ensuite vient un amplificateur qui amplifie le signal filtré. Il s’agit d’un amplificateur haute fréquence (amplificateur HF), car le signal a une fréquence élevée, par exemple $\qty{144,3}{\mega\hertz}$.
4. Démodulateur : Le signal amplifié est ensuite traité par le démodulateur. La démodulation est l’inverse de la modulation. Alors que lors de la modulation un signal (par exemple un signal vocal) est modulé sur une porteuse haute fréquence, lors de la démodulation c’est l’inverse qui se produit : le signal d’origine est récupéré à partir de la porteuse haute fréquence modulée. On obtient par exemple à nouveau le signal vocal qui a été prononcé dans le microphone de l’émetteur. On parle aussi de signal basse fréquence, en abrégé signal BF, car il présente des fréquences relativement basses, par exemple pour un signal vocal des fréquences inférieures à $\qty{20}{\kilo\hertz}$.
5. Amplificateur BF : Le signal démodulé est ensuite amplifié. Cette fois, il s’agit d’un amplificateur basse fréquence (amplificateur BF) pour amplifier le signal destiné au haut-parleur. Le symbole de l’amplificateur BF est le même que celui de l’amplificateur haute fréquence.
6. Haut-parleur : Le signal est maintenant converti par le haut-parleur d’une oscillation électrique en une onde sonore, et ainsi rendu audible à nouveau.

<indepth>
Dans le *filtre passe-bande*, les deux ondes barrées symbolisent que les fréquences au-dessus et en dessous de la bande de fréquences souhaitée sont bloquées. L’onde centrale signifie que la bande de fréquences souhaitée est laissée passer.
</indepth>

<indepth>
Le *démodulateur* est représenté par le symbole de circuit de la diode, le composant principal de nombreux démodulateurs. Le fonctionnement d’une diode a déjà été étudié dans la section [sec:diode_1].
</indepth>

[question:NF201]

Selon la structure exacte d’un récepteur, il possède différentes caractéristiques. Une caractéristique importante est la sensibilité. C’est la capacité du récepteur à recevoir des signaux faibles. Plus un récepteur est sensible, plus il peut recevoir des signaux faibles.

[question:NF303]
