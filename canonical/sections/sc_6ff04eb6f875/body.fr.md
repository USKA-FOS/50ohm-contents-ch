La *synthèse numérique directe*, en anglais *Direct Digital Synthesis* ou DDS en abrégé [index:Direkte Digitale Synthese] [index:DDS], sert à la génération de signaux périodiques avec une fréquence réglable très finement. Elle est aujourd'hui, outre la synthèse de fréquence avec des circuits PLL, fréquemment utilisée dans les équipements de radioamateur modernes. Un avantage essentiel d'une DDS réside dans le fait que la fréquence de sortie peut être réglée numériquement avec une très haute résolution. De plus, on peut passer très rapidement entre différentes fréquences, car aucune boucle de régulation ne doit se verrouiller sur une nouvelle fréquence, comme c'est le cas avec une PLL classique.

<margin>
[picture:1082:a_dds_aufbau:Schéma bloc d'un DDS (Direct Digital Synthesizer)]
</margin>

La structure fondamentale d'une DDS est représentée dans la figure [ref:a_dds_aufbau]. Un générateur d'horloge produit un signal d'horloge avec une fréquence fixe $f_\mathrm{Takt}$. À chaque impulsion d'horloge, un accumulateur de phase [index:DDS:Phasenakkumulator], appelé aussi simplement compteur d'adresses, augmente sa valeur de phase actuelle de l'incrément de phase $K$ :

$\varphi_{n+1} = \varphi_n + K$

L'incrément de phase $K$ est aussi appelé *Tuning Word*. Il détermine de combien de pas de phase l'accumulateur de phase est avancé à chaque impulsion d'horloge. La valeur actuelle de l'accumulateur de phase sert d'adresse pour une table de valeurs, également appelée *table de consultation*. Pour la génération d'une oscillation sinusoïdale, cette table contient les valeurs d'amplitude numériques d'une période sinusoïdale complète. Pour chaque valeur de phase, la valeur d'amplitude correspondante est lue dans la table sinusoïdale. La taille de l'incrément de phase $K$ détermine la vitesse à laquelle la table sinusoïdale est parcourue et donc la fréquence du signal de sortie. L'incrément de phase peut par exemple être commandé par un microcontrôleur. Un registre prend en charge la valeur d'amplitude numérique de manière synchrone avec le signal d'horloge et la transmet à un convertisseur numérique-analogique. Celui-ci convertit la séquence des valeurs d'amplitude numériques en un signal analogique, d'abord en forme d'escalier. Un passe-bas en aval élimine les composantes de signal haute fréquence indésirables et lisse le signal de sortie.

---

Un exemple illustre cela : avec un incrément de phase de $K=1$, la valeur de phase est augmentée à chaque impulsion d'horloge d'exactement un pas ($\varphi_{n+1} = \varphi_n + 1$). La table sinusoïdale est ainsi parcourue pas à pas. Lorsqu'une période complète est générée, le compteur d'adresses est réinitialisé et l'accumulateur de phase recommence depuis le début. Le signal de sortie qui en résulte est représenté dans la figure [ref:a_dds_phaseninkrement_k1].

<margin>
[picture:1083:a_dds_phaseninkrement_k1:Signal de sortie avec incrément de phase $K=1$]
</margin>

---

Si l'incrément de phase est doublé à $K=2$, la valeur de phase augmente de deux pas à chaque impulsion d'horloge ($\varphi_{n+1} = \varphi_n + 2$). Ainsi, seule une valeur de phase sur deux est appelée et la table sinusoïdale est parcourue deux fois plus vite. La durée d’une période du signal de sortie est divisée par deux et sa fréquence est doublée. Ceci est représenté dans la figure [ref:a_dds_phaseninkrement_k2].

<margin>
[picture:1084:a_dds_phaseninkrement_k2:Incrément de phase doublé et fréquence de sortie doublée]
</margin>

[question:AD620]
[question:AD621]

<indepth>
Si l'accumulateur de phase a une largeur de $N$ bits, il peut représenter $2^N$ valeurs de phase différentes. Lorsque la plus grande valeur est dépassée, le compteur déborde et recommence au début :

$\varphi_{n+1} = \left(\varphi_n + K\right) \bmod 2^N$

Ce débordement correspond au passage de $\qty{360}{\degree}$ à $\qty{0}{\degree}$. L'incrément de phase $K$ peut être choisi presque arbitrairement et ne doit pas être une puissance de deux. Cela permet de générer également des fréquences de sortie qui ne sont pas des diviseurs entiers de la fréquence d'horloge.

Une DDS n'est en outre pas limitée aux oscillations sinusoïdales. Si la table de valeurs contient par exemple les valeurs d'amplitude d'une onde triangulaire ou en dents de scie, la DDS peut aussi générer ces formes de signal.

La qualité du signal de sortie dépend principalement de la stabilité et du jitter [index:Jitter] du générateur d'horloge ainsi que de la résolution et de la linéarité du convertisseur numérique-analogique. En raison du nombre limité de valeurs de phase et d'amplitude, des erreurs de quantification et des composantes spectrales supplémentaires apparaissent. Un passe-bas en aval supprime une grande partie de ces composantes de signal indésirables.
</indepth>
