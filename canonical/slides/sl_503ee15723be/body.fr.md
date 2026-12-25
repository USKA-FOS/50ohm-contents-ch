--- style="font-size: 0.8em;"
## Ligne bifilaire

* L'impédance caractéristique $Z_0$ dépend du rapport de la distance double entre les centres des conducteurs ($a$) au diamètre du conducteur ($d$) ainsi que du diélectrique / matériau isolant
* Formule du recueil de formules avec $\epsilon_\mathrm{r}$ comme permittivité relative :

<fragment>
$Z_0 = \dfrac{\qty{120}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{2 \cdot a}{d}\right)}$
</fragment>

---
[question:AG305]
--- style="font-size: 0.8em;"
## Démarche de résolution
* donné : $d = \qty{2}{\milli\meter}$, $a = \qty{20}{\centi\meter}$, $\epsilon_\mathrm{r} \approx 1$ (air)
* recherché : $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{120}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{2 \cdot a}{d}\right)}\\ &= \dfrac{\qty{120}{\ohm}}{\sqrt{1}} \cdot \ln{\left(\dfrac{2 \cdot \qty{200}{\milli\meter}}{\qty{2}{\milli\meter}}\right)}\\ &\approx \qty{635}{\ohm}\end{split}$
</fragment>
--- style="font-size: 0.8em;"
## Ligne coaxiale

* L'impédance caractéristique $Z_0$ dépend du rapport du diamètre intérieur du conducteur extérieur ($D$) au diamètre du conducteur intérieur ($d$) ainsi que du diélectrique / matériau isolant
* Formule du recueil de formules avec $\epsilon_\mathrm{r}$ comme permittivité relative :

<fragment>
$Z_0 = \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}$
</fragment>

---
[question:AG306]
--- style="font-size: 0.8em;"
## Démarche de résolution
* donné : $D = \qty{5}{\milli\meter}$, $d = \qty{1}{\milli\meter}$, $\epsilon_\mathrm{r} \approx 1$ (air)
* recherché : $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}\\ &= \dfrac{\qty{60}{\ohm}}{\sqrt{1}} \cdot \ln{\left(\dfrac{\qty{5}{\milli\meter}}{\qty{1}{\milli\meter}}\right)}\\ &\approx \qty{97}{\ohm}\end{split}$
</fragment>
---
[question:AG307]
--- style="font-size: 0.8em;"
## Démarche de résolution
* donné : $d = \qty{0,7}{\milli\meter}$, $D = \qty{4,4}{\milli\meter}$, $\epsilon_\mathrm{r} = 2,29$ (PE)
* recherché : $Z_0$

<fragment>
$\begin{split}Z_0 &= \dfrac{\qty{60}{\ohm}}{\sqrt{\epsilon_\mathrm{r}}} \cdot \ln{\left(\dfrac{D}{d}\right)}\\ &= \dfrac{\qty{60}{\ohm}}{\sqrt{2,29}} \cdot \ln{\left(\dfrac{\qty{4,4}{\milli\meter}}{\qty{0,7}{\milli\meter}}\right)}\\ &\approx \qty{72,9}{\ohm} \approx \qty{75}{\ohm}\end{split}$
</fragment>
---
## Adaptation

* Lorsqu'un composant ou une antenne présentant exactement l'impédance caractéristique de la ligne est connecté, on parle d'adaptation
* En cas d'adaptation, les ondes ne sont pas réfléchies à la terminaison

---
[question:AG304]