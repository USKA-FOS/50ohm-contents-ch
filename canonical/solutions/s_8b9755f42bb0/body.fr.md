# Solution 1 :

Un dipôle demi-onde pour cette fréquence aurait une longueur d'environ $\qty{315}{\meter}$ et est donc difficilement réalisable pour la plupart des radioamateurs. En pratique, on utilise donc généralement des antennes fortement raccourcies, dont le rendement est nettement inférieur à celui d'un dipôle demi-onde non raccourci. Un gain d'antenne de $\qty{-20}{\dBd}$ est donc tout à fait plausible. Étant donné que le câble coaxial utilisé n'a qu'une faible longueur, son atténuation dans cette bande de fréquences peut être négligée.

Un indice pour cette question est donné par le [tableau d'aide OFCOM des bandes de fréquences](https://www.bakom.admin.ch/dam/de/sd-web/NMOiPhk4y4w5/hilfstabellen_frequenzbaender.pdf). La puissance maximale pour la bande des $\qty{630}{\meter}$ y est fixée à $\qty{5}{\watt}$ PIRE. Cela exclut donc $\qty{5}{\watt}$ et $\qty{50}{\watt}$ PAR ($\qty{5}{\watt}$ PAR correspondent à environ $\qty{8,2}{\watt}$ PIRE). Le calcul de la solution 2 montre laquelle des deux réponses restantes est correcte.

# Solution 2 :

Pour résoudre la question, on peut se référer au tableau des rapports de puissance dans le recueil de formules. Le facteur pour $\qty{-20}{\dB}$ y est indiqué comme $\num{0,01}$.

$\qty{50}{\watt}\cdot 0,01 = \qty{0,5}{\watt}$

La PIRE se réfère à un radiateur isotrope. Par rapport à un radiateur isotrope, un dipôle a un gain de 2,15 dB (facteur 1,64).

**Question supplémentaire : Calcule la PIRE et évalue la conformité !**

$P_\mathrm{PIRE}=0{,}5\cdot 1{,}64$

${P_\mathrm{PIRE}=0{,}82\mathrm{W}}$

Comparaison avec les limites légales

| Pays | Limite légale | Valeur calculée | Résultat |
| Allemagne | 1 W PAR | 0,5 W PAR | respectée |
| Suisse | 5 W PIRE | 0,82 W PIRE | respectée |

%ARK: Comparaison des deux pays introduite intentionnellement pour aborder la PIRE.