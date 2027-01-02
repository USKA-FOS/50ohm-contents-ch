<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificateur en montage à collecteur commun d'un transistor bipolaire]
</left>
<right>
* Les circuits amplificateurs des transistors bipolaires sont nommés d'après la borne traversée par le signal d'entrée et le signal de sortie
* Ou inversement : La borne à laquelle ni l'entrée ni la sortie ne sont directement connectées
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificateur en montage à collecteur commun d'un transistor bipolaire]
</left>
<right>
* Signal d'entrée : Source $\rightarrow$ Base $\rightarrow$ Collecteur $\rightarrow$ Tension d'alimentation $\rightarrow$ Source
* Signal de sortie : Collecteur $\rightarrow$ Charge $\rightarrow$ Tension d'alimentation $\rightarrow$ Collecteur
</right>
---
[question:AD401]
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificateur en montage à collecteur commun d'un transistor bipolaire]
</left>
<right>
* Le transistor nécessite un point de fonctionnement défini (BIAS)
* Il est fixé par le diviseur de tension à la base
</right>
--- 
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificateur en montage à collecteur commun d'un transistor bipolaire]
</left>
<right>
* La résistance d'émetteur génère une tension lorsque le courant traverse le transistor.
* Le courant circule de l'émetteur à travers la résistance vers la masse.
* Plus le courant est élevé, plus la tension à l'émetteur augmente.
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificateur en montage à collecteur commun d'un transistor bipolaire]
</left>
<right>
* La tension d'émetteur freine le flux de courant et empêche de fortes variations.
* Les changements de température influencent moins le transistor.
* $\rightarrow$ Le transistor reste fiable et fonctionne de manière uniforme.
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificateur en montage à collecteur commun d'un transistor bipolaire]
</left>
<right>
* Couplage d'entrée et de sortie des signaux à la base et à l'émetteur via des *condensateurs de couplage*
* Ils éloignent les composantes continues de l'étage amplificateur
* Le point de fonctionnement est stabilisé
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificateur en montage à collecteur commun d'un transistor bipolaire]
</left>
<right>
* Le condensateur de découplage dans la tension de service dérive les signaux HF et BF indésirables vers la masse
* Les effets de rétroaction dans l'étage et sur la tension d'alimentation sont évités
* Le collecteur est mis à la masse $\rightarrow$ La sortie est au même potentiel que l'entrée
</right>
---
<left>
[picture:140:a_kollektorschaltung_schaltbild:Amplificateur en montage à collecteur commun d'un transistor bipolaire]
</left>
<right>
* Le déphasage est de $\qty{0}{\degree}$
* L'impédance d'entrée est relativement élevée
* $\rightarrow$ Le gain en tension est d'environ $\num{0,9}$ à $\num{0,98}$ (toujours un peu inférieur à $1$)
* L'impédance de sortie est très faible par rapport à l'impédance d'entrée
</right>

---
[question:AD405]
---
[question:AD402]
---
[question:AD403]
---
### Étage tampon

* Application fréquente comme étage tampon entre un oscillateur et d'autres parties du circuit
* Charge l'oscillateur avec une impédance élevée
* $\rightarrow$ Moins de courant tiré de l'oscillateur
* $\rightarrow$ Découplage
* $\rightarrow$ Meilleure stabilisation en fréquence de l'oscillateur

---
[question:AD404]