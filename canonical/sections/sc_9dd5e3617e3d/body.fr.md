Comme déjà montré dans la section [sec:gleichrichter_1], une seule diode ne laisse passer que la demi-onde positive. Pour qu'une tension continue utilisable en résulte, au moins un condensateur supplémentaire est nécessaire, qui lisse la tension de sortie pulsatoire (voir le circuit [ref:a_einweggleichrichtung_c]).

<margin>
[picture:795:a_einweggleichrichtung_c:Redressement simple alternance avec condensateur]
</margin>

---

Pendant la demi-onde positive, la diode $D$ conduit et laisse passer le courant. Pendant ce temps, le condensateur $C_L$ se charge jusqu'à la valeur de crête de la tension alternative. Au moment de la demi-onde négative, la diode $D$ bloque le courant et le condensateur $C_L$ se décharge à travers la résistance de charge $R_L$.

Ainsi, une tension continue légèrement pulsatoire $U_L$ s'établit aux bornes de la résistance de charge $R_L$ (cf. fig.[ref:a_Restwelligkeit]). Plus la capacité du condensateur est grande, plus la tension continue aux bornes de la résistance de charge est lissée de manière uniforme.

<margin>
[picture:75:a_Restwelligkeit:Ondulation de la tension continue de sortie $U_L$]
</margin>

Pour le dimensionnement de la diode et du condensateur, nous devons cependant savoir que les tensions du transformateur sont indiquées comme tensions efficaces $U_{\mathrm{eff}}$. Nous devons donc déterminer au préalable la tension de crête $\hat{U}$.

$\hat{U} = \sqrt{2} \cdot U_{\mathrm{eff}}$

Si, par exemple, la tension $U_a = \qty{15}{\volt}$ est indiquée sur un transformateur, nous calculons :

$\hat{U} = \sqrt{2} \cdot U_{\mathrm{eff}} = \sqrt{2} \cdot \qty{15}{\volt} = \qty{21,21}{\volt}$

Ainsi, sans charge, une tension de crête à vide d'environ $\qty{21}{\volt}$ s'établira.

[question:AD302]

Pour la question suivante, nous devons appliquer le rapport de transformation du transformateur pour déterminer notre tension de sortie. Nous substituons donc pour la tension d'entrée efficace $U_{\mathrm{eff}}$ un vingtième de la tension d'entrée du transformateur de $\qty{230}{\volt}$. À partir de la tension de crête, nous pouvons alors ajouter à nouveau la moitié de la tension pour prendre en compte la marge de sécurité.

[question:AD303]

Pour résoudre l'exercice suivant, nous devons reconnaître que la valeur de crête de la demi-onde négative et la tension du condensateur s'additionnent et sollicitent la diode en polarisation inverse. C'est la tension la plus élevée qui peut apparaître aux bornes de la diode en polarisation inverse.

Nous calculons : $U_{\mathrm{sperr}} = 2 \cdot \hat{u}$
Il faut ensuite prendre en compte le rapport de transformation $5 : 1$ du transformateur secteur et la marge de sécurité de $\qty{20}{\percent}$.

[question:AD304]

<indepth>
%ARK:tinyurl-Link (https://tinyurl.com/22m65xlw) résolu, pour accéder directement - sans publicité ni délai - à la simulation falstad.
%ARK:Le paramètre running=true provoque un démarrage immédiat de la simulation.
%ARK:Le paramètre ctz désigne le circuit simulé.

Avec la [simulation d'un redressement simple alternance](https://www.falstad.com/circuit/circuitjs.html?ctz=CQAgjCAMB0l3BWcMBMcUHYMGZIA4UA2ATmIxAUgoqoQFMBaMMAKADcQU89OFDPuIACzYUUcDRCikVWdAQsAKgJ4o+wvFRFitUaGIYwhxSpCGRCfQnjD5s4aBjAjLkYmpTZsJYo3IxSYhYAEw0qNX5CFCFefjFgugAzAEMAVwAbABcWAGMQKJiI-OjhUXEYeHso6CFjUS4iShRibz04VgB3MNKxAp6oFgAnEBw49VH+qls4Fi6+oomiyFnimO0R1vXlgAcQTXD1ff77WRWJ9aOts9aio6WWXaFNWO71k4HdsAwx/i/+N/KKz+Ly4qnUyy6wPWoMmD26YHcq3AiPeEKRCN6JXuXSeU0RuJeywA9uBejEtNgEDFCOY9BApiwScx8uTSlTwIQ5BBuYzwEgaeIROywJy6ZxwLyeAKKeznjAIPZWEA&running=true) suivante, on peut observer de manière illustrative le comportement du redresseur simple alternance du circuit [ref:a_einweggleichrichtung_c]. L'ondulation résiduelle, comme montrée dans la figure [ref:a_Restwelligkeit], peut également être observée.
</indepth>
