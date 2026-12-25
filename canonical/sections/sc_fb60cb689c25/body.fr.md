---

De nombreux appareils radio sont équipés d'une prise dite de données, souvent marquée *DATA* ou *$\qty{9600}{\baud}$*, comme illustré sur la figure [ref:e_9600_port]. Ce port a été conçu à l'origine pour les applications Packet-Radio, aujourd'hui largement remplacées par HAMNET. Néanmoins, cette connexion peut également être utilisée pour d'autres modes, comme le système de transmission vocale numérique M17. Dans ce cas, un modem approprié – souvent appelé TNC – est connecté, comme illustré sur la figure [ref:m17_tnc].

<margin>
[photo:303:e_9600_port:Appareil radio avec port DATA]
[photo:185:m17_tnc:Module17, un TNC pour le système de transmission M17]
</margin>

La connexion $\qty{9600}{\baud}$ offre un accès direct au modulateur et au démodulateur de l'émetteur-récepteur, permettant de traiter les signaux avec une grande précision et peu de distorsion. Pour des débits de données plus élevés, comme ceux utilisés par les signaux numériques, par exemple en Packet-Radio $\qty{9600}{\baud}$ (protocole AX.25), il est nécessaire de contourner toute la chaîne audio avec sa réponse en fréquence limitée et ses filtrages (par exemple, le filtre micro et le préamplificateur). La chaîne audio d'un émetteur-récepteur est normalement accordée pour les signaux vocaux et possède une bande passante restreinte, souvent comprise entre $\qty{300}{\hertz}$ et $\qty{3000}{\hertz}$. Cette bande passante est insuffisante pour transmettre $\qty{9600}{\baud}$ de manière fiable, car un débit aussi élevé nécessite une bande passante plus large. Via la prise de données, les signaux sont transmis sans passer par les filtres, le traitement DSP et le processus de désaccentuation présents dans la chaîne audio. Cela réduit les distorsions et la latence, ce qui est crucial pour les transmissions numériques afin de minimiser le taux d'erreur.

En résumé : la connexion $\qty{9600}{\baud}$ est spécifiquement conçue pour traiter les données numériques directement et sans les limitations de la voie audio, ce qui est nécessaire pour une transmission de données haute vitesse fiable et efficace.


---

Les questions suivantes utilisent un émetteur-récepteur FM. À l'émission, le signal du port DATA est injecté directement avant le modulateur FM ; à la réception, il est prélevé directement après le démodulateur FM.

[question:EF309]
[question:EF219]

<indepth>
Pourquoi $\qty{9600}{\baud}$ ?
  
$\qty{9600}{\baud}$ ($\qty{9,6}{\kilo\bit\per\second}$, si une modulation avec un bit par symbole est utilisée) est un débit courant pour la communication numérique en radioamateurisme, notamment en Packet-Radio. Ce débit représente un compromis entre la vitesse réalisable et la faisabilité technique dans la bande de fréquences VHF/UHF, où la plupart des émetteurs-récepteurs FM opèrent.
</indepth>