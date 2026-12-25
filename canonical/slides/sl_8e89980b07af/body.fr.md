--- style="font-size: 0.8em;"
## Port de données (port 9600)

* Pour contourner les filtres, certains appareils radio FM offrent un port séparé pour les modes numériques
* Celui-ci est souvent étiqueté *DATA* ou *9600*
* 9600 correspond au débit en bauds ($\unit{\baud}$) qui peut être transmis
* On y connecte directement le TNC (Terminal Node Controller), qui est relié à l’ordinateur
* Aujourd’hui souvent réalisé directement sous forme de port USB

---

[photo:303:e_9600_port:Appareil radio avec port DATA]

--- style="font-size: 0.7em;"
## Connexion directe

<left>
* L’émission et la réception ont lieu sans filtre BF ni étage final BF
* Le modulateur FM ou le démodulateur FM est directement sollicité
* Les signaux ne sont pas déformés
</left>
<right>
[picture:354:e_9600_port_fm_sender:Émetteur FM avec injection du signal de données $\qty{9600}{\baud}$ au point 2]
[picture:355:e_9600_port_fm_empfaenger:Récepteur FM avec prélèvement du signal de données $\qty{9600}{\baud}$ au point 4]
</right>
---
## Applications

<left>
* Était utilisé autrefois pour Packet Radio
* Aujourd’hui pour des modes modernes et libres comme M17
</left>
<right>
[photo:185:m17_tnc:Module17, un TNC pour le procédé de transmission M17]
</right>

---
[question:EF309]
---
[question:EF219]