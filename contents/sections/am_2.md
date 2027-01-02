Plus une porteuse AM est modulée, plus son amplitude varie dans le temps. Sans modulation, seule la porteuse HF est émise avec une amplitude constante (voir figure [ref:modulationsgrad_0]). Avec une modulation croissante, l’amplitude de la porteuse HF suit de plus en plus le signal BF modulant, ce qui donne l’enveloppe typique (voir figure [ref:modulationsgrad_10]).

Le rapport entre l’amplitude du signal BF modulant et l’amplitude de la porteuse non modulée détermine le *taux de modulation* $m$. Pour un taux de modulation de $m=1$ soit $\qty{100}{\percent}$, la porteuse est entièrement exploitée. L’enveloppe oscille alors entre zéro et le double de la valeur de l’amplitude de la porteuse non modulée (voir figure [ref:modulationsgrad_100]).

[question:AE201]

<margin>
[picture:27:modulationsgrad_0:Taux de modulation de $\qty{0}{\percent}$ d’un signal AM]
[picture:26:modulationsgrad_10:Taux de modulation de $\qty{10}{\percent}$ d’un signal AM]
[picture:24:modulationsgrad_100:Taux de modulation de $\qty{100}{\percent}$ d’un signal AM]
</margin>

---

Dès que le taux de modulation dépasse $m=1$ soit $\qty{100}{\percent}$ (voir figure [ref:modulationsgrad_1000]), on parle de *surmodulation*. L’enveloppe atteint alors non seulement la valeur zéro, mais changerait mathématiquement de polarité au-delà. De ce fait, le signal ne peut plus être reproduit sans distorsion par un démodulateur d’enveloppe classique.

Sur des émetteurs réels, la surmodulation peut en outre entraîner une limitation et donc des composantes spectrales indésirables supplémentaires, appelées *splatter de bande latérale*. Pour éviter cela, le taux de modulation en AM conventionnelle ne doit pas dépasser $\qty{100}{\percent}$.

<margin>
[picture:28:modulationsgrad_1000:Taux de modulation de $> \qty{100}{\percent}$ (surmodulation) d’un signal AM]
</margin>

[question:AE204]
[question:AE203]

---

Le taux de modulation se calcule selon la formule suivante (voir figure [ref:modulationsgrad] et recueil de formules) :

$m = \frac{\hat{U}_\mathrm{mod}}{\hat{U}_\mathrm{T}}$


<margin>
[picture:328:modulationsgrad:Taux de modulation d’un signal AM]
</margin>

Essayez maintenant de lire les valeurs dans la question suivante et de calculer le taux de modulation $m$ :

[question:AE202]