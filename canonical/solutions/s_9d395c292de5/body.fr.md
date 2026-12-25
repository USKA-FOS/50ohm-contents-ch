Pour déterminer la tension aux bornes du condensateur de filtrage $C_S$, nous devons savoir que les condensateurs se chargent à la tension de crête $\hat{U}$ de la tension secondaire $U_{\mathrm{sek}}$ du transformateur.

$\hat{U}=U_{\mathrm{eff}}\cdot\sqrt{2}$

De plus, nous devons tenir compte du fait que le transformateur présente ou non un rapport de transformation *r*. Dans notre exemple, le transformateur a *r* = 8 : 1 et nous pouvons donc réarranger la formule $\frac{8}{1} = \frac{U_{\mathrm{prim}}}{U_{\mathrm{sek}}}$ pour trouver $U_{\mathrm{sek}}$. Nous obtenons ainsi l'équation suivante pour la valeur efficace de la tension secondaire :

$U_{\mathrm{sek}} = \frac{U_{\mathrm{prim}}}{8} = \frac{\qty{230}{\volt}}{8} = \qty{28,75}{\volt}$

$\hat{U}_{\mathrm{sek}} = U_{\mathrm{sek}} \cdot \sqrt{2} = \qty{28,75}{\volt} \cdot 1,414 \approx \qty{40,65}{\volt}$

Le condensateur de filtrage se charge donc à vide à environ 40 V (les chutes de tension aux diodes sont négligées ici).