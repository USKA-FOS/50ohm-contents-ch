## Antenne d’excitation (Feed)

<left>
[picture:850:a_parabolspiegel_schnitt:Coupe d’un réflecteur parabolique avec antenne]
</left>
<right>
* L’antenne d’excitation est placée au point focal devant le réflecteur parabolique
* Conviennent : dipôles, antennes hélicoïdales (polarisation circulaire) et antennes cornet
</right>

---
## Antenne cornet et guide d’ondes

<left>
[picture:1105:a_hornstrahler_folie:Antenne cornet]
</left>
<right>
* Les antennes cornet peuvent être alimentées par un guide d’ondes
* Dans les guides d’ondes, c’est-à-dire des tubes métalliques, l’énergie micro-ondes est guidée par réflexion sur les parois extérieures
</right>

---
## Guide d’ondes en détail

* Les guides d’ondes guident les micro-ondes en les réfléchissant sur leurs parois extérieures métalliques
* L’onde est rayonnée via un cornet ; inversement, les ondes reçues pénètrent dans le guide d’ondes via le cornet

---
[question:AG225]
--- style="font-size: 0.8em;"
## Gain d’un réflecteur parabolique

$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot d}{\lambda}\right)^2 \cdot \eta\right)}\unit{\dBi}$

* Calcul avec la formule dans le recueil de formules
* Dépend du rapport diamètre sur longueur d’onde et du rendement $\eta$
* Gain généralement très élevé

---
[question:AG226]
--- style="font-size: 0.8em;"
## Démarche de résolution

* données : $d = \qty{30}{\centi\meter}$, $f = \qty{5,7}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$ ; cherché : $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{5,7}{\giga\hertz}} \approx \qty{0,053}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,3}{\meter}}{\qty{0,053}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{25,1}{\dBi}$
</fragment>
---
[question:AG227]
--- style="font-size: 0.8em;"
## Démarche de résolution

* données : $d = \qty{80}{\centi\meter}$, $f = \qty{5,7}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$ ; cherché : $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{5,7}{\giga\hertz}} \approx \qty{0,053}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,8}{\meter}}{\qty{0,053}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{33,6}{\dBi}$
</fragment>
---
[question:AG228]
--- style="font-size: 0.8em;"
## Démarche de résolution

* données : $d = \qty{80}{\centi\meter}$, $f = \qty{10,4}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$ ; cherché : $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{10,4}{\giga\hertz}} \approx \qty{0,029}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{0,8}{\meter}}{\qty{0,029}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{38,8}{\dBi}$
</fragment>
---
[question:AG229]
--- style="font-size: 0.8em;"
## Démarche de résolution

* données : $d = \qty{120}{\centi\meter}$, $f = \qty{10,4}{\giga\hertz}$, $\eta_\mathrm{eff} = 1$ ; cherché : $g_i$

<fragment>
$\lambda = \frac{c}{f} = \frac{\qty{3\cdot 10^8}{\meter\per\second}}{\qty{10,4}{\giga\hertz}} \approx \qty{0,029}{\meter}$
</fragment>
<fragment>
$g_i = 10 \cdot \log_{10}{\left(\left(\frac{\pi \cdot \qty{1,2}{\meter}}{\qty{0,029}{\meter}}\right)^2 \cdot 1\right)}\unit{\dBi} \approx \qty{42,3}{\dBi}$
</fragment>