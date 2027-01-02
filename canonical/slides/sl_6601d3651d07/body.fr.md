## Types d’accumulateurs

Les types d’accumulateurs les plus courants en radioamateurisme :
* Accumulateur au plomb (Pb)
* Nickel-hydrure métallique (NiMH)
* Lithium-fer-phosphate (LiFePO4)

---
[photo:175:a_akku_lifepo4:LiFePO4]

<left>
* Capacité : $\qty{4200}{\milli\ampere\hour}$
* Tension : 4S1P / $\qty{13,2}{\volt}$
</left>
<right>
* Décharge : 30C continu / 40C en pointe
* Connecteur d’équilibrage : JST-XH
</right>

---
### Connexions

Exemples :

* 4S1P : 4 cellules en série, 1 branche
* 4S2P : 4 cellules en série, 2 branches en parallèle

<fragment>
Par cellule environ $\qty{3,2}{\volt}$ à $\qty{3,3}{\volt}$, donc<br/>$\qty{3,3}{\volt} \cdot 4 = \qty{13,2}{\volt}$
</fragment>

---
### Capacité

Exemple d’accumulateur : $\qty{4200}{\milli\ampere\hour} = \qty{4,2}{\ampere\hour}$

<fragment>
$\rightarrow$ utiliser pendant 1 heure avec $\qty{4,2}{\ampere}$ ou pendant 2 heures avec $\qty{2,1}{\ampere}$
</fragment>
<fragment>
$t = \frac{Q}{I}$
</fragment>
<fragment>
$t = \frac{\qty{4,2}{\ampere\hour}}{\qty{4,2}{\ampere}} = \qty{1}{\hour}$
</fragment>
<note>
le cas échéant, convertir les heures en secondes avec $\qty{1}{\hour} = \qty{3600}{\second}$
</note>
---
### Énergie électrique

Énergie électrique stockée dans l’accumulateur

$E = Q \cdot U$

<fragment>
Exemple d’accumulateur : $E = \qty{4,2}{\ampere\hour} \cdot \qty{13,2}{\volt} = \qty{55,44}{\watt\hour}$
</fragment>
---
### Courant de décharge

Indication sur l’exemple d’accumulateur : 30C

La décharge peut se faire à 30 fois la capacité $Q$

<fragment>
Courant de décharge = $30 \cdot \frac{1}{\unit{\hour}} \cdot \qty{4,2}{\ampere\hour} = \qty{126}{\ampere}$
</fragment>

<fragment>
L’accumulateur serait déchargé en 120 secondes.
</fragment>

<note>
La section des câbles est à prendre en compte
</note>

---
### Connexion en série d’accumulateurs

<left>
[photo:176:a_akku_4S1P:Connexion en série]
</left>
<right>
* Les tensions s’additionnent
* Ne connecter que des cellules ayant des caractéristiques identiques
</right>
<note>
Avec des caractéristiques différentes, les cellules s’influencent ou s’endommagent mutuellement
</note>

---
### Connexion en parallèle d’accumulateurs

<left>
[photo:177:a_akku_4S2P:Connexion en parallèle]
</left>
<right>
* Les tensions restent égales
* Les capacités s’additionnent
</right>
<note>
</note>

---
### Équilibreur

<left>
[photo:178:a_akku_lifepo4_anschluss:Connecteurs LiFePO4]
</left>
<right>
* Le connecteur d’équilibrage peut accéder à la tension de chaque cellule
* Circuit d’équilibrage pour égaliser les tensions
* Protection des cellules
* Moniteur de batterie
</right>
<note>
</note>

---
[question:AB210]
---
[question:AB209]
---
#### Méthode de résolution
* donné : $U = \qty{2}{\volt}$
* donné : $Q = \qty{10}{\ampere\hour}$
* donné : $N = 6$
* recherché : $U_{\mathrm{ges}}, Q_{\mathrm{ges}}$

<fragment>
$U_{\mathrm{ges}} = N \cdot U = 6 \cdot \qty{2}{\volt} = \qty{12}{\volt}$
</fragment>
<fragment>
$Q_{\mathrm{ges}} = Q \cdot 1 = \qty{10}{\ampere\hour}$
</fragment>
---

[question:AB211]
---
#### Méthode de résolution
* donné : $Q_{\mathrm{max}} = \qty{60}{\ampere\hour}$
* donné : $Q_{\qty{10}{\percent}} = 0,1 \cdot Q_\mathrm{max} = \qty{6}{\ampere\hour}$
* donné : $I = \qty{0,8}{\ampere}$
* recherché : $t$

<fragment>
$\begin{split} Q = I \cdot t \Rightarrow t &= \frac{Q}{I} = \frac{Q_{\mathrm{max}} - Q_{10\%}}{I}\\ &= \frac{\qty{54}{\ampere\hour}}{\qty{0,8}{\ampere}} = \qty{67,5}{\hour} \end{split}$
</fragment>

---
[question:AB501]
---
#### Méthode de résolution
* donné : $U = \qty{12}{\volt}$
* donné : $Q = \qty{5}{\ampere\hour}$
* recherché : $W$

<fragment>
$\begin{split} W &= P \cdot t = U \cdot I \cdot t = U \cdot Q\\ &= \qty{12}{\volt} \cdot \qty{5}{\ampere\hour} = \qty{60,0}{\watt\hour} \end{split}$
</fragment>