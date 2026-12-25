[index:Strahlungsleistung]

Dans la section [sec:effektive_strahlungsleistung_erp_1], nous avons déjà fait connaissance avec la *puissance rayonnée effective* (ERP). Contrairement à la PIRE, elle ne se réfère pas à un radiateur isotrope, mais à un dipôle demi-onde. Pour le calcul, seule la puissance qui arrive effectivement au point d'alimentation de l'antenne est déterminante. Les pertes dans la ligne d’alimentation, par exemple dues à l'atténuation du câble, doivent donc être soustraites de la puissance de sortie de l'émetteur.

La puissance rayonnée effective résulte de la puissance fournie à l'antenne et du gain d'antenne dans la direction considérée :

$P_\mathrm{ERP}=P_\mathrm{Ant}\cdot G_\mathrm{d}$

Ici, $G_\mathrm{d}$ est le gain d'antenne rapporté à un dipôle demi-onde en tant que facteur linéaire.

[question:AG501]

<indepth>
Puissance rayonnée effective ou puissance rayonnée équivalente ?

L'abréviation ERP signifie Effective Radiated Power (puissance rayonnée effective). Dans la littérature spécialisée, on trouve aussi la dénomination Equivalent Radiated Power (puissance rayonnée équivalente).

Il est intéressant de noter que l'Union internationale des télécommunications (UIT) elle-même utilise les deux dénominations : alors que le règlement des radiocommunications (RR, article 1.162) parle de Effective Radiated Power, diverses recommandations de l'UIT (par exemple UIT-T K.70 et K.91) utilisent la dénomination Equivalent Radiated Power.

Les autorités nationales des télécommunications, par exemple en Allemagne, au Canada et en Australie, utilisent également la dénomination Equivalent Radiated Power.

Les deux termes désignent la même grandeur physique, à savoir la puissance rayonnée rapportée à un dipôle demi-onde. Ils sont donc à comprendre comme synonymes.

Pour des raisons d'homogénéité, nous utilisons dans les textes pédagogiques de 50ohm de manière cohérente les dénominations

- « puissance rayonnée effective » pour ERP et

- « puissance isotrope rayonnée équivalente » pour PIRE.
  
</indepth>

La puissance au point d'alimentation de l'antenne peut être déterminée à partir de la puissance de sortie de l'émetteur et de l'atténuation de la ligne d’alimentation. Pour cela, l'atténuation est convertie en un facteur d'atténuation linéaire $D$. Pour une atténuation de par exemple $\qty{10}{\dB}$, ce facteur est de $\num{0,1}$, de sorte qu'il ne reste plus qu'un dixième de la puissance de l'émetteur à l'antenne :

$P_\mathrm{Ant}=D\cdot P_\mathrm{Sender}$

C'est seulement cette puissance effectivement fournie qui est ensuite multipliée par le gain d'antenne pour calculer l'ERP.

[question:AK104]

Pour la question suivante, il faut absolument faire attention aux signes de calcul. Les pertes sont soustraites de la puissance d'émission et ensuite multipliées par le facteur de gain ($G_\mathrm{Antenne}$).
Comme il s'agit de calculer l'ERP, la référence doit se faire à un dipôle demi-onde.

[question:AG502]

Un indice pour la solution correcte de la question suivante est déjà donné par la [table d'aide OFCOM des bandes de fréquences](https://www.bakom.admin.ch/dam/de/sd-web/NMOiPhk4y4w5/hilfstabellen_frequenzbaender.pdf) et la section [sec:antennengewinn]. Là, la puissance maximale pour la bande des $\qty{630}{\meter}$ est fixée à $\qty{5}{\watt}$ PIRE. Un dipôle demi-onde pour cette fréquence aurait une longueur d'environ $\qty{315}{\meter}$ et est donc difficilement réalisable pour la plupart des radioamateurs. En pratique, on utilise donc généralement des antennes fortement raccourcies, dont le rendement est nettement inférieur à celui d'un dipôle demi-onde non raccourci. Un gain d'antenne de $\qty{-20}{\dBd}$ est donc tout à fait plausible. Comme le câble coaxial utilisé n'a qu'une faible longueur, son atténuation dans cette bande de fréquences peut être négligée. Essayez maintenant de résoudre la question suivante.

[question:AG503]
