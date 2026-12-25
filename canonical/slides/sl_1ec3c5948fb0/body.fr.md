--- style="font-size: 0.8em;"
## Précision des fréquences et des plages de mesure

* Les précisions sont indiquées en $\unit{\percent}$ ($\qty{1}{\percent} = {1 \cdot \num{10^{-2}}}$) ou en parties par million ($\qty{1}{\ppm} = {1 \cdot \num{10^{-6}}}$)
* Parfois, elles sont directement indiquées en notation exponentielle, par exemple ${1 \cdot \num{10^{-7}}}$
* La précision indiquée est multipliée par la fréquence pour calculer l’écart possible des valeurs mesurées ou des affichages

<note>
Note sur la conversion et la représentation des puissances de dix :

$1 \cdot \num{10^{-2}} = \frac{1}{\num{10^2}}$
$1 \cdot \num{10^{-6}} = \frac{1}{\num{10^6}}$
etc.
</note>

---
[question:AA115]
---
#### Méthode de résolution
* donné : $f = \qty{435}{\mega\hertz}$
* cherché : $\qty{1}{\ppm}$ de $f$

<fragment>
$\qty{435}{\mega\hertz} \cdot \frac{1}{\num{10^6}} = \frac{435\cdot \qty{\cancel{10^6}}{\hertz}}{\cancel{\num{10^6}}} = \qty{435}{\hertz}$
</fragment>
---
[question:AA116]
---
#### Méthode de résolution partie 1
* donné : $f = \qty{14,200000}{\mega\hertz}$
* donné : $\textrm{Abw.} = \qty{10}{\ppm}$
* cherché : $f_{\mathrm{min}}, f_{\mathrm{max}}$

<fragment>
$\begin{split}f_{\mathrm{min}} &= f\,-\,f \cdot \frac{10}{\num{10^6}}\\ &= \qty{14,2}{\mega\hertz}\,-\,\frac{14,2\cdot \qty{\cancel{10^6}}{\hertz}\cdot 10}{\cancel{\num{10^6}}}\\ &= \qty{14,2}{\mega\hertz}\,-\,\qty{142}{\hertz}\\ &= \qty{14,199858}{\mega\hertz}\end{split}$
</fragment>
---
#### Méthode de résolution partie 2
* donné : $f = \qty{14,200000}{\mega\hertz}$
* donné : $\textrm{Abw.} = \qty{10}{\ppm}$
* cherché : $f_{\mathrm{min}}, f_{\mathrm{max}}$

<fragment>
$\begin{split}f_{\mathrm{max}} &= f\,+\,f \cdot \frac{10}{\num{10^6}}\\ &= \qty{14,2}{\mega\hertz}\,+\,\frac{14,2\cdot \qty{\cancel{10^6}}{\hertz}\cdot 10}{\cancel{10^6}}\\ &= \qty{14,2}{\mega\hertz}\,+\,\qty{142}{\hertz}\\ &= \qty{14,200142}{\mega\hertz}\end{split}$
</fragment>
---
[question:AI506]
---
#### Méthode de résolution
* donné : $f = \qty{29}{\mega\hertz}$
* donné : $\textrm{Abw.} = \qty{0,01}{\percent}$
* cherché : $\Delta f$

<fragment>
$\begin{split}\Delta f &= \qty{29}{\mega\hertz} \cdot \qty{0,01}{\percent}\\ &= 29\cdot \qty{\cancel{10^6}}{\hertz} \cdot 100\cdot \cancel{\num{10^{-6}}}\\ &= \qty{2900}{\hertz}\end{split}$
</fragment>
---
[question:AI507]
---
#### Méthode de résolution
* donné : $f = \qty{14100}{\kilo\hertz}$
* donné : $\textrm{Abw.} = \pm\qty{0,00001}{\percent}$
* cherché : $\Delta f$

<fragment>
$\begin{split}\Delta f &= \qty{14100}{\kilo\hertz} \cdot \qty{0,00001}{\percent}\\ &= 14,1\cdot \qty{\cancel{10^6}}{\hertz} \cdot 0,1\cdot \cancel{\num{10^{-6}}}\\ &= \qty{1,41}{\hertz}\end{split}$
</fragment>
---
[question:AI508]
---
#### Méthode de résolution
* donné : $f = \qty{100}{\mega\hertz}$
* donné : $\textrm{Abw.} = \pm\qty{1}{\ppm}$
* cherché : $\Delta f$

<fragment>
$\begin{split}\Delta f &= \qty{100}{\mega\hertz} \cdot \frac{1}{\num{10^6}}\\ &= \frac{100\cdot \qty{\cancel{10^6}}{\hertz}}{\cancel{10^6}}\\ &= \qty{100}{\hertz}\end{split}$
</fragment>
---
[question:AI509]
--- style="font-size: smaller;"
#### Méthode de résolution
* donné : $f = \qty{145}{\mega\hertz}$
* donné : $\textrm{Abw.} = \qty{10}{\ppm}$
* cherché : $f_{\mathrm{min}}, f_{\mathrm{max}}$

<fragment>
$\begin{split}\Delta f &= \qty{145}{\mega\hertz} \cdot \frac{10}{10^6}\\ &= \frac{145\cdot \qty{\cancel{10^6}}{\hertz} \cdot 10}{\cancel{10^6}}\\ &= \qty{1450}{\hertz}\end{split}$
</fragment>
<fragment>
<left>
$\begin{split}f_{\mathrm{min}} &= f\,-\,\Delta f\\ &= \qty{145}{\mega\hertz}\,-\,\qty{1450}{\hertz}\\ &= \qty{144,99855}{\mega\hertz}\end{split}$
</left>
<right>
$\begin{split}f_{\mathrm{max}} &= f\,+\,\Delta f\\ &= \qty{145}{\mega\hertz}\,+\,\qty{1450}{\hertz}\\ &= \qty{145,00145}{\mega\hertz}\end{split}$
</right>
</fragment>
---
[question:AI510]
---
#### Méthode de résolution
* donné : $f = \qty{144,400}{\mega\hertz}$
* donné : $\textrm{Abw.} = \qty{1}{\ppm}$
* donné : $f_{B,\mathrm{max}} = \qty{2,7}{\kilo\hertz}$
* cherché : $f_{B,\mathrm{max},\text{Abw}}$

<fragment>
<left>
$\begin{split}\Delta f &= \qty{144,4}{\mega\hertz} \cdot \frac{1}{\num{10^6}}\\ &= \frac{144,4\cdot \qty{\cancel{10^6}}{\hertz}}{\cancel{10^6}}\\ &= \qty{144,4}{\hertz}\end{split}$
</left>
</fragment>
<fragment>
<right>
$\begin{split}f_{B,\mathrm{max},\text{Abw}} &= f_{B,\mathrm{max}} + \Delta f\\ &= \qty{2,7}{\kilo\hertz} + \qty{144,4}{\hertz}\\ &= \qty{2,8444}{\kilo\hertz}\end{split}$
</right>
</fragment>
