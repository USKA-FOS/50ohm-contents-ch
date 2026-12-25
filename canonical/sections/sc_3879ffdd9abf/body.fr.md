<margin>
[picture:911:e_digitale_signalverarbeitung_blockschaltbild:Principe du traitement numérique du signal]
</margin>

Au cours des 25 dernières années, le monde a connu un changement technologique massif. La puissance de calcul des ordinateurs a été multipliée, et de plus en plus de tâches dans les appareils techniques sont réalisées par des micro-puces dans un espace minimal. Cette évolution continuera à un rythme effréné dans les années à venir. Tout cela modifie la manière dont les appareils, et en particulier le traitement du signal dans les équipements radio modernes, sont réalisés. Le traitement numérique du signal est désormais la technologie standard, et chaque appareil moderne repose sur cette technologie. Les processeurs de signal numérique et le principe fondamental du traitement numérique du signal jouent ici un rôle essentiel.

Le traitement numérique du signal ne se trouve pas seulement dans le domaine de la radio. De nombreux appareils, qu'il s'agisse de téléphones portables, de chaînes stéréo ou de systèmes d'imagerie dans le domaine médical, ainsi que pratiquement toutes les applications radio modernes, bénéficient de cette technique fascinante. Elle permet de réaliser à moindre coût des fonctions jusqu'alors inimaginables dans ces appareils.

Dans le domaine de la radio, on parle d'appareils SDR pour les équipements qui traitent les signaux au moyen du traitement numérique du signal. Dans ces appareils, au moins une partie du traitement du signal est réalisée en logiciel.

[question:EF603]

Pour pouvoir traiter numériquement des signaux analogiques continus, ceux-ci doivent d'abord être échantillonnés et convertis en valeurs numériques au moyen d'un convertisseur analogique-numérique (convertisseur A/N). On parle ici de numérisation du signal d'entrée analogique.

[question:EF602]

---
<margin>
[picture:411:e_digitale_signalverarbeitung:Représentation simple d'une onde sinusoïdale à partir de $\num{16}$ échantillons et $\num{7}$ valeurs]
</margin>

Le signal analogique est échantillonné à intervalles de temps fixes et représenté dans une plage de valeurs numériques (par exemple de $\num{-128}$ à $\num{+127}$). Chaque valeur représente une tension de signal mesurée spécifique, où des valeurs négatives sont généralement associées à des tensions négatives et des valeurs positives à des tensions positives. On peut se représenter cela un peu comme une caméra de cinéma qui capture des images d'une scène à intervalles réguliers. Les images capturées ont toujours un intervalle de temps fixe par rapport à l'image précédente et à l'image suivante et représentent la scène instantanée à de petits intervalles temporels. Ce processus s'appelle l'échantillonnage (en allemand, on pourrait le traduire par le mot Probenahme). Les valeurs de signal mesurées individuelles sont appelées échantillons. Dans la section suivante, nous examinerons ce processus de plus près.

Après la conversion A/N, les échantillons, qui sont sous forme de valeurs numériques, peuvent être traités ultérieurement de manière arbitraire par le traitement numérique du signal.

Après le traitement numérique du signal, on voudra généralement reconstituer un signal analogique à partir des signaux traités numériquement, par exemple pour la sortie sur un haut-parleur ou pour l'émission via une antenne. Pour reconvertir les valeurs numériques en un signal analogique, on a besoin à ce stade d'un convertisseur numérique-analogique (convertisseur N/A), qui représente pratiquement la contrepartie du convertisseur A/N décrit précédemment. Le convertisseur N/A reconvertit les valeurs numériques en valeurs de tension analogiques et permet ainsi la reconstruction d'un signal analogique à partir des valeurs numériques.

[question:EF601]