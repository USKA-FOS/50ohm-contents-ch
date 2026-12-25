Une ligne d’alimentation peut être représentée comme un circuit composé de nombreuses petites inductances et capacités, comme le montre la figure [ref:a_wellenwiderstand]. À partir de ces grandeurs linéiques appelées inductance linéique $L'$ en $\unit{\henry\per\meter}$ et capacité linéique $C'$ en $\unit{\farad\per\meter}$, on obtient l’impédance caractéristique $Z_0$ de la ligne. De manière générale :

$Z_0 = \sqrt{\frac{L'}{C'}}.$

<margin>
[picture:1108:a_wellenwiderstand:Impédance caractéristique d’une ligne d’alimentation]

| X: Propriété               | l: Valeur                               |
| Impédance                     | $\qty{50}{\ohm}$                      |
| Bande de fréquences              | $ < \qty{1}{\giga\hertz}$             |
| Capacité linéique              | $\qty{100}{\pico\farad\per\meter}$    |
| Inductance linéique           | $\qty{0,25}{\micro\henry\per\meter}$  |
| Vitesse de propagation  | $\qty{66}{\percent}$                  |
[table:a_rg58:Données techniques extraites d’une fiche technique d’un câble coaxial RG‑58]
</margin>

Le tableau [ref:a_rg58] présente les données techniques d’un câble coaxial RG‑58. L’impédance caractéristique est de $\qty{50}{\ohm}$, la capacité linéique de $\qty{100}{\pico\farad\per\meter}$ et l’inductance linéique de $\qty{0,25}{\micro\henry\per\meter}$. À partir de ces valeurs, on peut calculer l’impédance caractéristique avec la formule ci-dessus :

$Z_0 = \sqrt{\frac{\qty{0,25}{\micro\henry\per\meter}}{\qty{100}{\pico\farad\per\meter}}} = \sqrt{\qty{2500}{\ohm\squared}} = \qty{50}{\ohm}$

Si ces capacités et inductances linéiques ne sont pas connues, il existe des formules dans le recueil de formules qui se basent sur les dimensions géométriques de la ligne et la permittivité relative du diélectrique / matériau isolant.

L’impédance caractéristique $Z_0$ d’une ligne bifilaire symétrique dépend par exemple de l’écartement entre les conducteurs ($a$) et de leur diamètre ($d$), ainsi que de la permittivité relative $\epsilon_\mathrm{r}$ du diélectrique / matériau isolant situé entre eux. L’équation donnée dans le recueil de formules est valable pour $a/d > 2,5$ :

$Z_0 = \dfrac{\qty{120}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{2\cdot a}{d}\right)}$

Ici, $\ln$ désigne le logarithme népérien.

[question:AG305]

L’impédance caractéristique $Z_0$ d’une ligne coaxiale dépend du rapport entre le diamètre intérieur du conducteur extérieur ($D$) et le diamètre du conducteur intérieur ($d$), ainsi que du diélectrique / matériau isolant situé entre eux. Nous tirons du recueil de formules :

$Z_0 = \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}$

Ici, $\ln$ est le logarithme népérien et $\epsilon_\mathrm{r}$ la permittivité relative du diélectrique / matériau isolant.

[question:AG306]
[question:AG307]

Lorsqu’une ligne est terminée par son impédance caractéristique, c’est‑à‑dire lorsqu’une extrémité est connectée à un composant ou une antenne présentant exactement la même résistance que l’impédance caractéristique de la ligne, on parle d’adaptation. Dans ce cas, les ondes ne sont pas réfléchies à cette extrémité du câble.

[question:AG304]
