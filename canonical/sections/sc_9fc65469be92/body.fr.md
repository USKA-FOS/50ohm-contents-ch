<margin>
[include:hamnet_map]

[photo:1003:hamnet_link_titlis:Site du Titlis, installation de la SWISS-ARTG, Dieter HB9CJD en train de configurer la liaison HAMNET vers HB9BA (Weissenstein), un réflecteur de 85 cm pour 5 GHz]
</margin>

Dans le chapitre [sec:linkstrecken], nous avons appris les bases des liaisons point à point et les règlements pertinents de l'OFCOM. Ici, nous abordons concrètement la technique du HAMNET.

Le HAMNET occupe un rôle particulier dans le radioamateurisme – un réseau réservé exclusivement aux radioamateurs. Le HAMNET (Highspeed Amateurradio Multimedia Network) est un réseau basé sur IP, développé et exploité par des radioamateurs. Son fonctionnement est similaire à celui d'Internet, mais il utilise principalement des liaisons radio pour la transmission de données.

À l'origine, le HAMNET a été conçu comme un remplacement progressif du réseau Packet-Radio existant depuis les années 1980 et l'a désormais presque entièrement remplacé. Les connexions de données rapides entre les différents points d'accès et nœuds sont principalement réalisées sur les bandes micro-ondes de 6 cm, 9 cm et 13 cm. L'image [ref:hamnet_link_titlis] montre comment l'antenne pour une telle connexion est installée sur le Titlis. Pour accéder au HAMNET, il faut une vue dégagée vers un nœud HAMNET avec accès utilisateur ainsi qu'un émetteur-récepteur WLAN adapté avec une antenne directionnelle.

---

<margin>
La [*SWISS-ARTG*](https://www.swiss-artg.ch/index.php?id=9) offre à ses membres un accès VPN via la [HAMCloud](https://www.swiss-artg.ch/index.php?id=37). Cela permet d'accéder au HAMNET même si un accès direct par radio n'est pas possible.

[Devenez membre de la SWISS-ARTG dès maintenant !](https://www.swiss-artg.ch/index.php?id=11)
</margin>

On peut utiliser le HAMNET exactement comme Internet, dans le cas le plus simple avec un navigateur web. C'est possible parce que le protocole dit Internet (IP) et tout ce qui s'y appuie peut également être utilisé à d'autres fins qu'Internet.

[question:EE414]

Le HAMNET est, tout comme Internet, un ensemble de nombreux réseaux individuels. Si deux participants ne peuvent pas se joindre directement, les paquets de données sont alors acheminés via d'autres nœuds.

[question:EE412]

Dans de telles structures étendues, on crée de l'ordre en numérotant tous les ordinateurs. Les numéros des participants sont appelés adresses IP. Il existe les versions IPv4 et IPv6. Pour notre loisir, il suffit généralement de se familiariser avec la version 4, plus simple.

---

Les adresses IPv4 sont des nombres binaires d'une longueur de 32 bits. Elles s'écrivent avec quatre nombres décimaux, chacun représentant 8 bits, séparés par des points. Le nombre maximal possible est 255, correspondant au nombre binaire 11111111.

Pour tous les ordinateurs situés dans le même réseau, le début des adresses IP est identique. Cette partie réseau a une longueur variable. Les grands réseaux nécessitent une grande partie des 32 bits pour numéroter leurs ordinateurs dans la partie dite hôte à la fin. Ils utilisent pour cela une partie réseau plus courte. Pour les petits réseaux, c'est exactement l'inverse.

La longueur de la partie réseau s'indique le plus simplement par une barre oblique après l'adresse IP. 141.17.5.18/24 signifie par exemple que la partie réseau a une longueur de 24 bits. Pour tous les ordinateurs du même réseau, l'adresse commence par 141.17.5. Il ne reste que 8 des 32 bits pour numéroter toutes les stations. Il s'agit donc d'un réseau relativement petit.

<indepth>
*Classless Inter-Domain Routing (CIDR)*

La notation avec la barre oblique, par exemple /24, fait partie de la méthode CIDR. Auparavant, il n'existait que trois tailles de réseau fixes, les classes A (/8), B (/16) et C (/24). Pour 300 ordinateurs, un réseau de classe C était trop petit et un de classe B avec environ 65 000 adresses était beaucoup trop grand.

Depuis 1993, la partie réseau peut avoir une longueur arbitraire. Chaque bit supplémentaire divise par deux le nombre d'adresses : un réseau /24 a 256 adresses, un /25 en a 128 et un /26 en a 64. Deux d'entre elles sont normalement réservées.

De plus, des réseaux adjacents peuvent être agrégés : 141.17.4.0/24 et 141.17.5.0/24 deviennent 141.17.4.0/23. Les routeurs distants n'ont alors besoin que d'une entrée au lieu de deux.

On entend néanmoins encore les anciennes désignations, surtout « classe C » pour un réseau /24.
</indepth>

---

La plupart des appareils réseau exigent une autre notation, à savoir le masque de sous-réseau (voir figure [ref:netzmaske]). Ce sont 32 bits dans la même notation que les adresses IP. Les bits qui représentent la partie réseau sont marqués par un 1 et les bits de la partie hôte par un 0. Le masque de réseau commence donc avec autant de uns que la partie réseau est longue. Le reste est complété par des zéros. Les réseaux domestiques et les petits réseaux d'entreprise utilisent presque toujours le masque de réseau 255.255.255.0, ce qui signifie la même chose que /24.

Les appareils réseau ne peuvent communiquer directement entre eux qu'à l'intérieur de leur propre réseau local. Ils le reconnaissent en déduisant de leur propre adresse IP et de leur masque de sous-réseau la même partie réseau que celle du partenaire. Dans tous les autres cas, ils envoient les données à un routeur. C'est une station intermédiaire qui relie deux réseaux ou plus. Si un appareil est directement connecté à plusieurs réseaux, il a sa propre adresse IP dans chacun d'eux. La figure [ref:netzwerk] montre un exemple : le routeur de gauche relie le réseau interne au réseau des serveurs. Dans le réseau interne, il a l'adresse 10.33.0.1, dans le réseau des serveurs, l'adresse 141.17.5.18.

<margin>
[picture:699:netzmaske:Adresse IPv4 et masque de réseau en notation décimale et binaire]
</margin>

<margin>
[picture:706:netzwerk:Extrait d'une infrastructure réseau]
</margin>

Tous les participants d'un réseau doivent pouvoir utiliser le routeur quasiment simultanément. C'est pourquoi dans les réseaux IP, aucune ligne fixe n'est établie. Au lieu de cela, les ordinateurs divisent tous les flux de données en paquets, c'est-à-dire en courts segments. Le routage de ces paquets individuels s'appelle la commutation de paquets.

[question:EE413]
