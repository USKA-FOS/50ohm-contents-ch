Une forme particulière de modulation numérique est la modulation par déplacement de fréquence audio (AFSK). Contrairement à ASK, le « A » ne signifie pas amplitude, mais audio, donc des fréquences audibles (basse fréquence) : on effectue une modulation par déplacement de fréquence (FSK) dans une bande nettement inférieure à $\qty{20}{\kilo\hertz}$. On utilise souvent la bande d’environ $\qty{300}{\hertz}$ à $\qty{2700}{\hertz}$.

Un signal AFSK ainsi généré peut être transmis exactement comme la parole humaine, que ce soit par téléphone ou par appareil de radiotéléphonie. Pour une émission par radio, une modulation supplémentaire doit avoir lieu, par exemple par FM, AM ou BLU. Si la BLU est utilisée, le signal sur la bande n’est plus distinguable d’un signal FSK.

<indepth>
*APRS* (Automatic Packet Reporting System) est un procédé numérique en radioamateurisme, avec lequel les positions, états et messages courts des radioamateurs sont automatiquement transmis, relayés par radio et souvent aussi affichés via Internet, cf. [APRS.fi](https://50ohm.de/aprs). Sur $\qty{144,800}{\mega\hertz}$, les radioamateurs utilisent l’AFSK avec des appareils radio FM pour les émissions APRS, qui sont relayées par des digipeaters. 
</indepth>

L’AFSK atteint généralement seulement de faibles débits de transmission de données. Seulement peu de données peuvent donc être transmises par unité de temps. En revanche, cela fonctionne avec presque tous les appareils radio. Une connexion microphone et haut-parleur suffit. Pour l’APRS sur $\qty{144,800}{\mega\hertz}$, on utilise par exemple un débit de transmission de données de $\qty{1200}{\bit\per\second}$.

[question:EE408]