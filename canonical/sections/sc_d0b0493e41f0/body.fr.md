%EVT: Info pour la relecture : Certains contenus (fréquence d'appel, téléphonie SSB) ont été déplacés ici depuis l'ancien chapitre 2.16. Les autres contenus sont nouveaux.

<margin>
**Source de référence :** <br/> Les plans de bande de l'IARU Région 1 (en anglais) sont disponibles sur [IARU-R1, page « Band plans »](https://www.iaru-r1.org/on-the-air/band-plans/)
</margin>

Dans cette section, il s'agit notamment des plans de bande de ces deux bandes de radioamateurisme que tu utiliseras probablement dès ton premier jour en tant que radioamateur fraîchement diplômé - la bande des 2 mètres et la bande des 70 centimètres :
- elles sont souvent utilisées pour les liaisons radio locales et régionales ;
- presque tous les émetteurs-récepteurs portatifs et presque tous les émetteurs-récepteurs installés dans une voiture peuvent au moins émettre et recevoir sur ces deux bandes ;
- de nombreux relais sont présents sur ces deux bandes ;
- les deux bandes sont accessibles à tous les radioamateurs, y compris ceux titulaires de la licence novice.

Il est donc utile d'examiner de plus près les plans de bande correspondants (cf. figures [ref:n_iaru_bandplan_2m] et [ref:n_iaru_bandplan_70cm]) :

----

<margin>

**Termes :**
- **VHF** signifie *Very High Frequency* et désigne la bande de fréquences avec des longueurs d'onde de 1 m à 10 m.
- **UHF** signifie *Ultra High Frequency* et désigne la bande de fréquences avec des longueurs d'onde de 10 cm à 1 m.

Ces désignations sont examinées plus en détail dans la section [sec:frequenzspektrum].

</margin>

**Fréquences d'appel**

Dans les plans de bande pour les bandes VHF (bandes 6 m, 4 m et 2 m) et UHF (bandes 70 cm, 23 cm et 13 cm), il existe pour certains modes de radiotéléphonie des « fréquences d'appel » (désignées par « calling » dans le plan de bande IARU). Concrètement, il y a :

- Radiotéléphonie FM (désignée comme « FM calling » dans le plan de bande IARU)
- Téléphonie numérique (« digital voice calling »)

La radiotéléphonie FM est un procédé de transmission analogique. La téléphonie numérique regroupe tous les procédés de transmission numériques pour la radiotéléphonie. La différence technique entre analogique et numérique, ainsi qu'entre les différents procédés de transmission, sera abordée plus loin dans le cours.

---

<tip>
Si tu réussis l'examen de radioamateur dans un avenir proche, tu devrais connaître par cœur les deux **fréquences d'appel pour la radiotéléphonie FM** suivantes :
- dans la bande des 2 m : 145,500 MHz
- dans la bande des 70 cm : 433,500 MHz
</tip>

Les fréquences d'appel doivent en principe être réservées aux appels, c'est-à-dire qu'une fois qu'une liaison est établie après un appel, il faut se mettre d'accord sur une autre fréquence et poursuivre la liaison radio là-bas. Pour cela, il suffit de passer à une fréquence libre dans le voisinage proche de ce segment de fréquence, qui est éloignée d'au moins une bande passante de la fréquence d'appel.

---

<margin>
[photo:102:n_iaru_bandplan_2m:Plan de bande IARU $\qty{2}{\meter}$]

[photo:103:n_iaru_bandplan_70cm:Plan de bande IARU $\qty{70}{\centi\meter}$]
</margin>

**Radiotéléphonie SSB sans fréquence d'appel**

Pour un autre procédé de transmission, la radiotéléphonie SSB analogique, la réglementation est un peu différente. Ici, aucune fréquence d'appel n'est prévue, mais un « centre d'activité » (comme appris dans la section [sec:iaru_bandplan_2m]). Ce terme est associé ici à deux affirmations : d'une part, la fréquence mentionnée ne doit pas être réservée ou libérée pour les appels. D'autre part, il est recommandé de chercher un correspondant dans le voisinage proche de cette fréquence, que ce soit en tant que station appelante (c'est-à-dire je me place sur une fréquence libre et j'appelle CQ) ou en tant que station à la recherche (c'est-à-dire je balaie ce segment de bande pour entendre si quelqu'un appelle CQ et je lui réponds alors).

**Divers segments de bande à usage exclusif**

Typique des plans de bande des bandes 2 m et 70 cm (et en partie aussi des autres plans de bande VHF et UHF) est qu'il existe divers segments de bande réservés exclusivement à un usage :

- Communication via des relais
- Communication via des satellites de radioamateurisme ou des satellites de communication ayant, entre autres, une charge utile de radioamateurisme.
- Communication spatiale

Pour la communication via des relais (angl. *repeater*), il y a deux segments de bande chacun : Dans le segment « repeater output », on ne doit qu'écouter, car c'est là que les relais émettent. Et dans le segment « repeater input », on ne doit émettre que si l'on souhaite communiquer spécifiquement via un relais donné. Pour cela, il faut se trouver dans la zone de réception de ce relais et connaître sa fréquence d'entrée et, le cas échéant, le sous-ton. Tout cela est expliqué en détail dans la section [sec:relaisfunkstellen]. Toute autre émission est indésirable.

Pour la communication via des satellites, il existe des segments appelés « satellite uplink », « satellite downlink » ou « satellite exclusive ». Ici aussi, on ne doit utiliser ces fréquences que si l'on souhaite communiquer via un satellite spécifique, que l'on connaît ses fréquences de liaison montante et descendante, que l'on possède l'équipement approprié et que l'on connaît les heures de passage.

Le segment « Space Communication » est réservé aux stations de radioamateurisme situées dans l'espace (angl. *space*). Par exemple, les astronautes de l'ISS utilisent cette bande de fréquences pour des liaisons radioamateur.

Et dans les bandes VHF et UHF également, il existe quelques segments réservés aux balises. Cela a déjà été traité dans la section [sec:iaru_bandplan_2m].

<margin>
**Abréviation « MGM » dans le plan de bande :** <br/> MGM signifie « Machine Generated Mode » (modes de fonctionnement générés par machine) et désigne les modes de fonctionnement qui sont générés par ordinateur à la station émettrice et décodés par ordinateur à la station réceptrice (Cet ordinateur est surtout connecté à l'appareil radio pour les appareils plus anciens, souvent intégré dans l'appareil radio pour les appareils plus récents). Des exemples typiques de MGM sont les modes de fonctionnement RTTY, PSK31, Olivia, MSK144, JT65, FT8, FT4, JTTY, etc.
</margin>
