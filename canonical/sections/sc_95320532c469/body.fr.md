La puissance d'émission générée par l'émetteur doit être rayonnée par l'antenne aussi complètement et sans pertes que possible. C'est pourquoi des lignes de transmission spéciales, appelées lignes de transmission dans le jargon technique, sont nécessaires.

<margin>
[photo:65:n_Koax_Detail:Détail d'un câble coaxial]
</margin>

Le *câble coaxial* est le plus répandu (figure [ref:n_Koax_Detail]). Dans le langage courant, on parle souvent de câbles coax en abrégé. Les câbles coaxiaux sont constitués d'un conducteur intérieur et d'un conducteur extérieur isolés l'un de l'autre. Le conducteur extérieur entoure le conducteur intérieur de manière tubulaire, et l'extérieur du câble est recouvert d'une gaine protectrice. Il existe des câbles coaxiaux dans une grande variété de versions :
* épais ou fins
* avec un conducteur intérieur flexible ou rigide
* avec des conducteurs extérieurs en tresse de fils et/ou en feuille, voire en tube de cuivre massif

% Après ticket #20292449, supprimé pour l'instant
%<margin>
%L'*atténuation* peut être illustrée par le jet d'eau d'un tuyau d'arrosage : si le tuyau est court, un jet d'eau puissant sort à l'extrémité. Si le tuyau est très long, le jet d'eau qui sort est faible.
%</margin>

<margin>
[photo:66:n_Koaxialkabel:Exemples de câbles coaxiaux courants]
</margin>

Mais même dans le meilleur câble coaxial, il y a une perte, car une partie de la puissance d'émission est convertie en chaleur. L'*atténuation du câble*, indiquée dans les fiches techniques généralement en décibels ($\unit{\dB}$) par $\qty{100}{\meter}$, indique l'importance des pertes d'une ligne de transmission. Plus un câble coaxial est long, plus la perte due à l'atténuation est élevée. La fréquence de l'oscillation électrique joue également un rôle : l'atténuation du câble augmente avec la fréquence.

[question:NG207]

Une autre caractéristique importante des lignes de transmission est l'*impédance caractéristique*, exprimée en ohms ($\unit{\ohm}$). Il s'agit d'une propriété qui dépend de la structure de la ligne, notamment de la distance entre le conducteur intérieur et le conducteur extérieur. La longueur de la ligne n'a aucun effet sur l'impédance caractéristique.

Lorsque l'on connecte des lignes de transmission ayant des impédances caractéristiques différentes, des réflexions indésirables d'oscillations haute fréquence se produisent au point de connexion. Une partie de la puissance d'émission est ainsi réfléchie vers l'émetteur et ne peut donc pas être rayonnée. Dans le pire des cas, la puissance réfléchie peut même endommager l'émetteur.

La connexion d'antenne des équipements de radioamateurisme est presque toujours conçue pour une impédance caractéristique de $\qty{50}{\ohm}$. En conséquence, les câbles coaxiaux courants en radioamateurisme ont une impédance caractéristique de $\qty{50}{\ohm}$. Dans la technique de télévision, les câbles coaxiaux avec une impédance caractéristique de $\qty{75}{\ohm}$ sont également courants. On trouve plus rarement des câbles coaxiaux de $\qty{60}{\ohm}$.

[question:NG201]
