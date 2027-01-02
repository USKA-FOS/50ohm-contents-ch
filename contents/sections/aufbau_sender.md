<margin>
[picture:735:aufbau_sender:Diagramme en blocs d'un émetteur AM simple]
</margin>

La figure [ref:aufbau_sender] montre avec quels composants on peut construire un émetteur AM. Certains blocs nous sont déjà connus du récepteur, d'autres sont nouveaux :
1. Microphone : Le microphone convertit les ondes sonores de la parole en oscillations électriques basse fréquence. On peut aussi utiliser, par exemple pour des modes de transmission numériques, le signal basse fréquence de la sortie audio d'un ordinateur.
2. Amplificateur basse fréquence : Le signal du microphone ou de l'ordinateur est d'abord amplifié.
3. Mélangeur : Le mélangeur combine la porteuse haute fréquence générée par l'oscillateur (4) avec l'oscillation basse fréquence du microphone ou de l'ordinateur. Cela a pour effet que la porteuse haute fréquence est modulée en amplitude par le signal vocal ou de données.
4. Oscillateur : L'oscillateur génère l'oscillation haute fréquence à la fréquence sur laquelle on veut émettre, par exemple $\qty{29,5}{\mega\hertz}$.
5. Filtre passe-bande : Comme le mélangeur, de par son fonctionnement, génère en plus des fréquences souhaitées d'autres fréquences indésirables, celles-ci doivent être bloquées par un filtre de bande.
6. Amplificateur haute fréquence : Le signal haute fréquence est maintenant amplifié pour atteindre la puissance d'émission souhaitée.
7. Filtre passe-bas : Comme l'amplification peut aussi générer des fréquences indésirables, il faut maintenant filtrer à nouveau.
8. Antenne : Le signal haute fréquence est maintenant envoyé à l'antenne et rayonné par celle-ci sous forme d'onde radio.

<indepth>
Lorsqu'un mélangeur combine deux signaux, cela correspond mathématiquement à une multiplication des deux signaux. C'est pourquoi on retrouve aussi la croix de multiplication dans le symbole de bloc du mélangeur. Le fonctionnement précis d'un mélangeur est traité dans la section [sec:mischer].
</indepth>

[question:NF401]
[question:NF403]

Pour la question suivante, il est important de se rappeler qu'un émetteur nécessite un oscillateur et un mélangeur.

[question:NF402]

Une installation de radioamateur doit être construite et exploitée selon les règles de l'art généralement reconnues. Cela vaut bien sûr tout particulièrement pour les émetteurs.

