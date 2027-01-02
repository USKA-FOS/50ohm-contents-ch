## Filtres dans la conversion A/N et N/A

[picture:1131:a_adc_dac_filter:Conversion A/N et N/A avec filtre anti-repliement et filtre de reconstruction]

* Avant le convertisseur A/N : *Filtre anti-repliement*
* Après le convertisseur N/A : *Filtre de reconstruction*
* Les deux filtres atténuent les composantes fréquentielles indésirables

<note>
La figure montre toute la chaîne de traitement du signal, depuis un signal d'entrée analogique, en passant par le traitement numérique du signal, jusqu'au retour à un signal de sortie analogique.

Avant le convertisseur A/N se trouve le filtre anti-repliement. Après le convertisseur N/A se trouve le filtre de reconstruction.

Nous allons maintenant examiner plus en détail pourquoi ces deux filtres sont nécessaires.
</note>

---

## Repliement au niveau du convertisseur A/N

* Pour l'échantillonnage, on a : $f_\mathrm{S}>2\cdot f_\mathrm{max}$
* À l'entrée, des fréquences plus élevées indésirables peuvent également être présentes
* Si la fréquence d'échantillonnage est trop faible pour celles-ci, des fréquences apparentes apparaissent
* Celles-ci sont appelées *repliements*

<note>
Via une antenne, nous recevons généralement non seulement le signal souhaité, mais aussi de nombreuses autres composantes fréquentielles.

Si la fréquence d'échantillonnage est trop faible pour l'une de ces composantes fréquentielles, elle peut apparaître après la numérisation comme une autre fréquence qui n'était pas du tout présente dans le signal d'origine.

Nous avons déjà rencontré cet effet avec le théorème d'échantillonnage.
</note>

--- style="font-size: smaller;"

## Filtre anti-repliement

[picture:1131:a_adc_dac_filter_aa:Conversion A/N et N/A avec filtre anti-repliement et filtre de reconstruction]

* Le filtre se trouve *avant* le convertisseur A/N
* Il limite la bande de fréquences du signal d'entrée
* Des filtres passe-bas ou passe-bande peuvent être utilisés
* Les composantes fréquentielles critiques doivent être suffisamment atténuées

<fragment>
En particulier, les fréquences au-dessus de $\frac{f_\mathrm{S}}{2}$ ne doivent pas atteindre librement le convertisseur A/N.
</fragment>

<note>
Le filtre anti-repliement empêche les fréquences d'atteindre le convertisseur A/N pour lesquelles la fréquence d'échantillonnage n'est pas suffisamment élevée.

Selon l'application, un filtre passe-bas ou passe-bande peut par exemple être utilisé. Pour les signaux vocaux, un passe-bande peut par exemple être judicieux.

Il est crucial que les composantes fréquentielles qui pourraient provoquer un repliement soient suffisamment atténuées avant la numérisation.
</note>

---

[question:AF622]

---

[question:AF623]

---
## Générateur de fréquence d'échantillonnage

<left>
[picture:1132:a_anit_alias:Filtre anti-repliement, convertisseur A/N et générateur d'horloge]
</left>
<right>
* Le convertisseur A/N a besoin d'une horloge pour l'échantillonnage
* L'horloge détermine les instants des différents échantillons
* Sa fréquence détermine la fréquence d'échantillonnage
* La fréquence d'horloge peut être fixe ou pilotable
</right>

<note>
Le générateur de fréquence d'échantillonnage détermine quand le convertisseur A/N acquiert chaque nouvel échantillon.

Sa fréquence détermine donc directement la fréquence d'échantillonnage. La fréquence d'horloge peut être fixe ou, par exemple, être pilotée par un microcontrôleur.
</note>

---

[question:AF620]

---

## Retour au signal analogique

* Le convertisseur N/A génère à nouveau des valeurs de tension analogiques à partir d'échantillons numériques
* Les valeurs sont délivrées à intervalles de temps fixes
* À la sortie, une forme de signal idéalement lisse n'apparaît pas d'emblée
* Des transitions abruptes contiennent des composantes haute fréquence

<note>
Du côté de la sortie, le processus inverse a lieu.

Le convertisseur N/A délivre les différentes valeurs numériques sous forme de valeurs de tension analogiques. En raison de la sortie discrète dans le temps, une forme de signal idéalement lisse n'apparaît pas initialement.

En particulier, des transitions et des bords abrupts contiennent des composantes de signal haute fréquence supplémentaires.
</note>

--- style="font-size: smaller;"

## Filtre de reconstruction

<left>
[picture:300:a_adc_4bit:Signal avant le filtre de reconstruction]
</left>
<right>
[picture:299:a_adc_12bit:Signal après le filtre de reconstruction]
</right>

* Le filtre de reconstruction se trouve *après* le convertisseur N/A
* Il laisse passer la bande de fréquences utile souhaitée
* Les composantes de signal haute fréquence indésirables sont atténuées
* Des filtres passe-bas ou passe-bande peuvent être utilisés

<fragment>
Il en résulte à nouveau un signal de sortie analogique aussi propre que possible.
</fragment>

<note>
Le filtre de reconstruction élimine les composantes de signal haute fréquence indésirables à la sortie du convertisseur N/A.

À gauche est représenté un signal avant le filtrage. Les bords clairement visibles contiennent des composantes haute fréquence.

Après le filtrage, une forme de signal plus lisse apparaît, se rapprochant du signal analogique souhaité.

Selon l'application, un filtre passe-bas ou passe-bande peut par exemple être utilisé pour cela.
</note>

---

[question:AF624]

---

[question:AF625]