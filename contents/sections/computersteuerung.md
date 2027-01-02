L'idée fondamentale derrière la télégraphie Morse, qui consiste à transmettre des caractères individuels d'un texte, est appelée télégraphie et a été continuellement développée. Une étape importante a été de connecter des téléscripteurs à des appareils radio via un modem. Ainsi, le téléscripteur radio a été inventé pour envoyer et recevoir automatiquement des textes par radio. L'abréviation RTTY du terme anglais *radio teletype* est encore utilisée comme désignation. Aujourd'hui, cette tâche du téléscripteur radio est généralement prise en charge par l'ordinateur. Cela permet d'utiliser, outre la méthode RTTY classique, de nombreux autres procédés de transmission numérique, également appelés modes numériques.

<indepth>
Un *téléscripteur* est un appareil permettant de transmettre des messages sous forme de texte via des signaux électriques.
</indepth>

<margin>
[photo:92:n_computersteuerung_funkfernschreiber:Téléscripteur radio]
</margin>

---

Tout d'abord, un ordinateur approprié doit être connecté à l'appareil radio. La connexion peut, dans le cas le plus simple, se faire directement via la prise audio ou l'interface USB. En principe, une connexion audio est nécessaire, ainsi que, le cas échéant, des signaux de commande. La figure [ref:n_computersteuerung_verbindungen] montre quelques variantes. Une connexion fréquemment disponible sur les émetteurs-récepteurs pour les signaux de commande est l'interface dite CAT. CAT signifie *Computer Aided Tuning* ou *Computer Aided Transceiver*. Via cette interface, vous pouvez commander l'émetteur-récepteur et interroger des valeurs, par exemple la fréquence, la puissance d'émission et l'état PTT.

<margin>
[picture:630:n_computersteuerung_verbindungen:Exemples de connexions entre un ordinateur et un appareil radio]
</margin>

Cependant, la connexion entre l'ordinateur et l'émetteur-récepteur peut entraîner des perturbations des signaux transmis ou des rétroactions de l'appareil radio sur le PC. Différentes interfaces pour modes numériques, en tant que solutions matérielles, simplifient la connexion et incluent des mesures contre de tels problèmes. Ces interfaces peuvent également être utilisées à d'autres fins, par exemple pour l'exploitation à distance ou pour l'enregistrement du trafic radio avec un logiciel approprié. Pour certaines procédures, il existe également des modems matériels, où la conversion entre les données et les signaux audio s'effectue dans un appareil dédié.

[question:NF114]
[question:NF116]

Il existe également d'autres effets involontaires. L'ordinateur pourrait passer en émission de manière inattendue ou émettre des sons de notification d'autres programmes en cours d'exécution. Parfois, on entend par exemple d'autres radioamateurs émettre accidentellement le son de démarrage du système d'exploitation. Si l'appareil radio émet de manière inattendue, des personnes travaillant sur l'installation d'antenne ou se trouvant accidentellement à proximité immédiate pourraient être mises en danger.

[question:NF117]

---

Pour certains procédés de transmission, la prise microphone de l'appareil radio est inadaptée, car les étages d'amplification et de filtrage suivants sont optimisés pour la parole et traitent différemment les sons plus aigus ou plus graves. C'est pourquoi les appareils radio ont souvent une prise de données analogique dédiée, étiquetée par exemple DATA ou 9600. En utilisant cette prise spéciale, certains étages d'amplification et de filtrage sont contournés et les signaux sont transmis avec le moins de distorsion possible.

<indepth>
La désignation *9600* vient du fait que cette prise a été introduite pour le Packet-Radio autrefois très utilisé, afin de permettre la transmission de données à $\qty{9600}{\baud}$. Aujourd'hui, cette prise est utilisée par exemple pour la transmission numérique de la parole et est parfois exploitée à des vitesses plus élevées.
</indepth>

[question:NF115]
