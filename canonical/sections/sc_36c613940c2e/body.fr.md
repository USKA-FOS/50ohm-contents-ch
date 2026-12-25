Les oscillateurs commandés en fréquence peuvent être réalisés de différentes manières. Une possibilité est l’*oscillateur commandé en tension* (VCO, de l’anglais *Voltage Controlled Oscillator*).

[question:AD601]

<margin>
[picture:752:a_vco_schaltung:Circuit VCO avec diode à capacité variable]
</margin>

---

Pour rendre la fréquence de l’oscillateur variable, on peut insérer dans son circuit oscillant une diode à capacité variable dont la capacité peut être influencée par une tension continue (voir figure [ref:a_vco_schaltung]). Une modification de cette tension continue entraîne alors une modification correspondante de la fréquence de l’oscillateur. Ceci permet d’accorder l’oscillateur au moyen d’une tension de commande.

La diode à capacité variable est polarisée en inverse. Plus la tension inverse de la diode augmente, plus sa capacité diminue, celle-ci étant déterminée par la taille de la jonction (transition PN). La jonction s’agrandit lorsque la tension inverse appliquée augmente, ce qui réduit la capacité et donc augmente la fréquence du circuit oscillant selon la formule de Thomson.

Inversement, la jonction de la diode à capacité variable se réduit lorsque la tension inverse appliquée diminue, ce qui augmente la capacité et donc diminue la fréquence du circuit oscillant. La tension inverse peut être générée par exemple par un potentiomètre ou un circuit de commande.

<tip>
Plus la tension aux bornes de la diode à capacité variable augmente, plus la distance entre les « plaques » ($d$) s’accroît. Il est toujours judicieux de consulter le recueil de formules pour comprendre ces chaînes d’effets.

$C = \varepsilon_0 \cdot \varepsilon_r \cdot \frac{A}{d}$

$f = \frac{1}{2\pi\sqrt{L\cdot C}}$

$U \uparrow \quad\rightarrow\quad C \downarrow \quad\rightarrow\quad f \uparrow$

$U \downarrow \quad\rightarrow\quad C \uparrow \quad\rightarrow\quad f \downarrow$
</tip>

[question:AD218]

Pour tous les circuits oscillateurs, quelle que soit leur réalisation, des rétroactions indésirables peuvent entraîner des instabilités de fréquence. Ceci vaut aussi bien pour les VCO que pour les VFO (par exemple avec des condensateurs variables rotatifs) ainsi que pour d’autres oscillateurs.

[question:AD611]