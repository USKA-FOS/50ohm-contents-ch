Le contrôle automatique de gain *(Automatic Gain Control, abrégé AGC)* assure dans les récepteurs que le signal BF de sortie (volume de réception) reste quasiment constant même avec un signal HF d'entrée fluctuant au récepteur (par exemple à cause du fading) et réduit les variations de volume. Pour cela, le niveau de réception à la sortie de la branche de réception est détecté et le gain HF est réglé en conséquence. Ainsi, le volume après la démodulation reste approximativement le même. L'AGC ne doit pas être confondu avec l'ALC (Automatic Level Control), qui se trouve dans la branche d'émission.

<margin>
[picture:1055:e_agc:AGC dans un récepteur superhétérodyne]
</margin>

---

L'AGC peut, selon l'équipement du récepteur, être ajusté concernant son comportement de réponse (temps d'attaque, temps de déclin). Les désignations courantes à cet effet sont AGC Slow, AGC Normal, AGC Fast, qui décrivent le comportement temporel de réponse. Le réglage AGC Slow ou Normal est généralement pertinent pour le fonctionnement en SSB. En fonctionnement en télégraphie (CW), le réglage AGC Fast ou Normal est généralement pertinent, afin que les signaux forts ne puissent pas masquer les signaux faibles et que la régulation suive rapidement. Pour les procédés de transmission numériques, il peut être utile de désactiver l'AGC.

[question:EF211]
[question:EF212]

<tip>
L'AGC peut aussi être complètement désactivé sur certains récepteurs. Un contrôle manuel du gain HF est alors possible, par exemple en modifiant le potentiomètre RF-Gain. Ceci n'est cependant pertinent que pour des applications particulières (par exemple surmodulation de l'étage d'entrée HF à cause de signaux forts), ainsi que potentiellement pour les procédés de transmission numériques.
</tip>