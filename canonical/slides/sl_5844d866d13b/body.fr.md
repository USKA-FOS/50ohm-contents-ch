* *Circuit intégré (IC)* : Circuits intégrés
* Circuit complexe sur un substrat semi-conducteur
* Facilitent la construction de circuits électroniques

---
[question:AC601]
---
## Circuit intégré micro-ondes monolithique (MMIC)

* Amplificateur large bande avec peu de composants
* Impédance d'entrée et de sortie typique de $\qty{50}{\ohm}$
* Combine des composants actifs et passifs

---
[question:AC602]
---
[question:AC603]
---
[question:AC604]
---
### Câblage du MMIC

<left>
[picture:773:a_mmic:Circuit MMIC]
</left>
<right>
* Le point de fonctionnement est réglé via $R_{\textrm{BIAS}}$
* Les condensateurs isolent la tension continue
* Les bornes 2 et 4 sont à la masse
* Borne 1 : entrée HF, borne 3 : sortie HF et alimentation (bias)
* $U_{\textrm{CC}}$ chute aux bornes de $R_{\textrm{BIAS}}$ et du MMIC
</right>
<note>
</note>

---
[question:AF425]
---
#### Méthode de résolution
* donné : $U_{\textrm{D}} = \qty{4}{\volt}$
* donné : $U_{\textrm{CC}} = \qty{13,5}{\volt}$
* donné : $I_{\textrm{D}} = \qty{10}{\milli\ampere}$
* cherché : $R_{\textrm{BIAS}}$

<fragment>
$R_{\textrm{BIAS}} = \frac{U_{\textrm{CC}} - U_{\textrm{D}}}{I_{\textrm{D}}} = \frac{\qty{13,5}{\volt} - \qty{4}{\volt}}{\qty{10}{\milli\ampere}} = \qty{950}{\ohm}$
</fragment>

---
[question:AF426]
---
#### Méthode de résolution
* donné : $U_{\textrm{D}} = \qty{4}{\volt}$
* donné : $U_{\textrm{CC}} = \qty{13,8}{\volt}$
* donné : $I_{\textrm{D}} = \qty{15}{\milli\ampere}$
* cherché : $R_{\textrm{BIAS}}$

<fragment>
$\begin{split} R_{\textrm{BIAS}} &= \frac{U_{\textrm{CC}} - U_{\textrm{D}}}{I_{\textrm{D}}} = \frac{\qty{13,8}{\volt} - \qty{4}{\volt}}{\qty{15}{\milli\ampere}}\\ &= \qty{653,3}{\ohm} \rightarrow \qty{680}{\ohm} \end{split}$
</fragment>

---
[question:AF427]
--- style="font-size: 0.8em;"
#### Méthode de résolution
* donné : $U = \qty{9}{\volt}$
* donné : $R_{\textrm{BIAS}} = \qty{470}{\ohm}$
* donné : $U_{\textrm{D}} = \qty{4}{\volt}$
* cherché : $P$
* Approche : le courant traversant $R_{\textrm{BIAS}}$ est le même partout, car aucun autre consommateur ohmique n'est présent dans le circuit

<fragment>
$I_{\textrm{D}} = \frac{U_{\textrm{BIAS}}}{R_{\textrm{BIAS}}} = \frac{U-U_{\textrm{D}}}{R_{\textrm{BIAS}}} = \frac{\qty{9}{\volt}-\qty{4}{\volt}}{\qty{470}{\ohm}} = \qty{10,64}{\milli\ampere}$
</fragment>
<fragment>
$P = U_{\textrm{D}} \cdot I_{\textrm{D}} = \qty{4}{\volt} \cdot \qty{10,64}{\milli\ampere} \approx \qty{43}{\milli\watt}$
</fragment>
