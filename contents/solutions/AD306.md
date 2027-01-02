Per determinare la tensione sul condensatore di livellamento $C_S$, dovremmo sapere che i condensatori si caricano alla tensione di picco $\hat{U}$ della tensione secondaria $U_{\mathrm{sek}}$ del trasformatore.

$\hat{U}=U_{\mathrm{eff}}\cdot\sqrt{2}$

Inoltre, dobbiamo considerare se il trasformatore ha un rapporto di trasformazione *r*. Nel nostro esempio, il trasformatore ha *r* = 8 : 1 e quindi possiamo risolvere la formula $\frac{8}{1} = \frac{U_{\mathrm{prim}}}{U_{\mathrm{sek}}}$ per $U_{\mathrm{sek}}$. Otteniamo così la seguente equazione per il valore efficace della tensione secondaria:

$U_{\mathrm{sek}} = \frac{U_{\mathrm{prim}}}{8} = \frac{\qty{230}{\volt}}{8} = \qty{28,75}{\volt}$

$\hat{U}_{\mathrm{sek}} = U_{\mathrm{sek}} \cdot \sqrt{2} = \qty{28,75}{\volt} \cdot 1,414 \approx \qty{40,65}{\volt}$

Quindi, a vuoto, il condensatore di livellamento si carica a circa 40 V (le cadute di tensione sui diodi qui sono trascurate).