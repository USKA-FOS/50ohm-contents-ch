<left>
[photo:299:StepUpDownWandler: Convertisseurs abaisseurs et élévateurs (Buck-Boost)]
</left>
<right>
* Convertit des tensions continues $\rightarrow$ convertisseur DC/DC
* Par ex. de $\qty{13,8}{\volt}$ à $\qty{5}{\volt}\rightarrow$ Step-DOWN (abaisseur)
* Par ex. de $\qty{12}{\volt}$ à $\qty{19}{\volt}\rightarrow$ Step-UP (élévateur)
</right>
<note>
Le convertisseur Buck-Boost sur l’image peut être réglé de 0,5 V à 25 V en sortie. La puissance maximale est de 25 W.
</note>
---
### Rendement

* Des pertes surviennent à cause des composants dans le circuit
* Rendement $\eta$, généralement indiqué en $\%$

<fragment>
$\eta = \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}}$
</fragment>

---
[question:AB213]
---
#### Méthode de résolution
* donné : $U_{\textrm{in}} = \qty{12}{\volt}$
* donné : $U_{\textrm{out}} = \qty{5}{\volt}$
* donné : $I_{\textrm{in}} = \qty{2}{\ampere}$
* donné : $I_{\textrm{out}} = \qty{3}{\ampere}$
* recherché : $\eta$

<fragment>
$\begin{split} \eta &= \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}} = \frac{U_{\mathrm{out}} \cdot I_{\mathrm{out}}}{U_{\mathrm{in}} \cdot I_{\mathrm{in}}}\\ &= \frac{\qty{5}{\volt} \cdot \qty{3}{\ampere}}{\qty{12}{\volt} \cdot \qty{2}{\ampere}} = \frac{\qty{15}{\watt}}{\qty{24}{\watt}} = \num{0,625} = \qty{62,5}{\percent} \end{split}$
</fragment>
---
[question:AB214]
---
#### Méthode de résolution
* donné : $U_{\mathrm{in}} = \qty{5}{\volt}$
* donné : $U_{\mathrm{out}} = \qty{12}{\volt}$
* donné : $I_{\mathrm{in}} = \qty{3}{\ampere}$
* donné : $I_{\textrm{out}} = \qty{1}{\ampere}$
* recherché : $\eta$

<fragment>
$\begin{split} \eta &= \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}} = \frac{U_{\mathrm{out}} \cdot I_{\mathrm{out}}}{U_{\mathrm{in}} \cdot I_{\mathrm{in}}}\\ &= \frac{\qty{12}{\volt} \cdot \qty{1}{\ampere}}{\qty{5}{\volt} \cdot \qty{3}{\ampere}} = \frac{\qty{12}{\watt}}{\qty{15}{\watt}} = \num{0,8} = \qty{80}{\percent} \end{split}$
</fragment>
