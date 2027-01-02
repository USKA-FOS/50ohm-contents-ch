<left>
[picture:965:a_brueckenlgeichrichter:Redresseur en pont]
</left>
<right>
* Schéma de redresseur étendu et courant
* Les deux demi-ondes sont utilisées
* Tension continue pulsée à la sortie avec une fréquence double de celle de la tension d'entrée
</right>
--- style="font-size: smaller;"
[include:applet_gleichrichter_2]

---
[question:AD305]
---
### Lissage
<left>
[picture:66:a_netzteil_Ucs:Circuit redresseur avec lissage]
</left>
<right>
* Avec condensateur de charge $C_L$ et filtre LC avec $C_S$
* Amplitudes plus petites de la tension continue pulsée
* Les condensateurs se chargent jusqu'à la tension crête secondaire
</right>
<note>
</note>
---
[question:AD306]
--- style="font-size: 0.8em;"
#### Démarche de résolution
* donné : $U_P = \qty{230}{\volt}$
* donné : $r = 8:1$
* donné : $U_D = \qty{0,6}{\volt}$
* recherché : $\hat{U}$

<fragment>
$r = \frac{U_P}{U_S} \Rightarrow U_S = \frac{U_P}{r} = \frac{\qty{230}{\volt}}{8} = \qty{28,75}{\volt}$
</fragment>
<fragment>
La tension des diodes ($2 \cdot \qty{0,6}{\volt}$) est ici faible et peut être négligée.
$\hat{U} = U_S \cdot \sqrt{2} = \qty{28,75}{\volt} \cdot 1,41 \approx \qty{40}{\volt}$
</fragment>
