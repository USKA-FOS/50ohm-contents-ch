## Atténuation du câble

* L'intensité du signal d'un signal haute fréquence diminue avec l'augmentation de la longueur du câble
* Appelée *atténuation du câble*
* Les connecteurs peuvent aussi atténuer le signal
* C'est indésirable

---
## Indication en décibels

<left>
* L'atténuation est généralement indiquée en décibels ($\unit{\dB}$)
* Quand on parle d'atténuation, le nombre reste positif
</left>
<right>
* Convertir le facteur de puissance en $\unit{\dB}$
* Ou consulter le recueil de formules
</right>

<note>
* C'est un peu déroutant, mais sinon les réponses à l'examen sont fausses
* Dans une considération globale des gains et des pertes, l'atténuation compte cependant négativement
</note>

---
[question:EG309]
---
[question:EG310]
---
[question:EG308]
---
## Pertes de câble

* Toutes les pertes qui se produisent dans les câbles
* L'antenne et l'amplificateur amplifient le signal, mais ne modifient pas les pertes de câble

---
[question:EG307]
--- style="font-size: 0.7em;"
## Diagramme d'atténuation du câble

<left>
* Dans l'annexe du recueil de formules
* Atténuations de différents câbles en fonction de la fréquence
* Référence à $\qty{100}{\meter}$ – pour des câbles plus courts, il faut convertir
</left>
<right>
[picture:202:e_kabeldaempfung_diagramm:Diagramme d'atténuation du câble dans l'annexe du recueil de formules]
</right>

<note>
* zoomer éventuellement ici
</note>

---

[question:EG312]
---
## Méthode de résolution

* recherché : atténuation pour $\qty{100}{\meter}$ de câble RG58 à $\qty{145}{\mega\hertz}$
* solution : lecture sur le diagramme
* point d'intersection de la ligne RG58 avec $\qty{145}{\mega\hertz}\rightarrow \qty{20}{\dB}$

---
[question:EG311]
---
## Méthode de résolution

* recherché : atténuation pour $\qty{20}{\meter}$ avec $\qty{20}{\dB}$ d'atténuation sur $\qty{100}{\meter}$
* solution : règle de trois

$\dfrac{\qty{20}{\dB}}{\qty{100}{\meter}} = \dfrac{x}{\qty{20}{\meter}}$
$x = \dfrac{\qty{20}{\dB}\cdot \qty{20}{\meter}}{\qty{100}{\meter}} = \qty{4}{\dB}$

---
[question:EG313]
--- style="font-size: 0.8em;"
## Méthode de résolution

* recherché : atténuation pour $\qty{15}{\meter}$ de câble RG58 à $\qty{145}{\mega\hertz}$
* solution : lecture sur le diagramme et règle de trois
* point d'intersection de la ligne RG58 avec $\qty{145}{\mega\hertz}\rightarrow \qty{20}{\dB}$
* conversion pour $\qty{15}{\meter}$ avec la règle de trois :

$\dfrac{\qty{20}{\dB}}{\qty{100}{\meter}} = \dfrac{x}{\qty{15}{\meter}}$
$x = \dfrac{\qty{20}{\dB}\cdot \qty{15}{\meter}}{\qty{100}{\meter}} = \qty{3}{\dB}$

---
[question:EG314]
---
[question:EG315]
---
[question:EG316]