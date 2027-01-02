Les applications des atténuateurs ont déjà été abordées dans la section [sec:vorverstaerker_daempfungsglied]. Nous examinons maintenant différentes formes de réalisation d'atténuateurs.

Les atténuateurs sont souvent nécessaires en technique HF pour affaiblir de manière définie les niveaux de signal. Par exemple, un atténuateur de puissance peut réduire la puissance de sortie d'un émetteur au point que son signal de sortie n'endommage ni ne surmodule les appareils de mesure connectés. On utilise également des atténuateurs pour réduire les niveaux d'entrée des amplificateurs et récepteurs à une valeur définie.

Un atténuateur doit toujours être conçu pour une impédance système définie concernant l'entrée et la sortie. Pour les atténuateurs à structure symétrique, les impédances d'entrée et de sortie sont identiques. Il s'agit souvent des $\qty{50}{\ohm}$ usuels en technique HF. Pour qu'un atténuateur présente les impédances requises à son entrée et sa sortie, une terminaison adaptée en impédance est nécessaire des deux côtés. Ceci est réalisé par un réseau de résistances approprié.

Il existe différentes variantes de circuits, qui diffèrent par l'agencement des résistances. Les deux variantes les plus courantes sont l'atténuateur en T (cf. figure [ref:a_daempfungsglied_t]) et l'atténuateur en $\pi$ (cf. figure [ref:a_daempfungsglied_pi]). Dans les deux variantes, l'atténuation est obtenue par un réseau de résistances qui convertit la puissance injectée en chaleur.

<margin>
[picture:342:a_daempfungsglied_pi:Atténuateur en configuration PI avec source et résistance de charge]
</margin>

<margin>
[picture:341:a_daempfungsglied_t:Atténuateur en configuration T avec source et résistance de charge]
</margin>

[question:AD801]
[question:AD802]

---

L'atténuation d'un atténuateur est généralement indiquée en dB (décibel) et se réfère à la puissance. Par exemple, $\qty{20}{\dB}$ signifie une atténuation de la puissance d'entrée par un facteur $\num{100}$. La puissance de sortie après cet atténuateur n'est donc plus que $\frac{1}{100}$ de la puissance d'entrée, ce qui, dans le cas d'une puissance d'entrée de $\qty{100}{\watt}$, correspond à une puissance de sortie de $\qty{1}{\watt}$.

Pour les atténuateurs ohmiques, l'atténuation se fait par conversion de la puissance injectée en chaleur. Si, par exemple, un signal de $\qty{100}{\watt}$ est atténué de $\qty{20}{\dB}$ comme décrit précédemment, $\qty{99}{\watt}$ sont transformés en chaleur dans l'atténuateur. La puissance restante de $\qty{1}{\watt}$ est alors encore disponible à la sortie de l'atténuateur.

[question:AD806]
[question:AD803]
[question:AD804]
[question:AD805]

Un atténuateur symétrique peut par exemple être construit sous forme de réseau en T ou en $\pi$ avec des résistances. La dénomination résulte de l'apparence de l'agencement des résistances dans le circuit.

<indepth>
Les valeurs des résistances pour un atténuateur en $\pi$ pour une impédance de $\qty{50}{\ohm}$ peuvent être calculées avec les formules suivantes :

$R_1 = R_3 = \qty{50}{\ohm} \cdot \left( \frac{10^{\frac{a}{20}}+1}{10^{\frac{a}{20}}-1}\right)$

Où $a$ est l'atténuation souhaitée en $\unit{\dB}$.

$R_2 = \frac{\qty{50}{\ohm}}{2} \cdot \left( 10^{\frac{a}{20}} - \frac{1}{10^{\frac{a}{20}}}\right)$

Les valeurs des résistances pour un atténuateur en T pour une impédance de $\qty{50}{\ohm}$ peuvent être calculées avec les formules suivantes :

$R_1 = R_3 = \qty{50}{\ohm} \cdot \left( \frac{10^{\frac{a}{20}}-1}{10^{\frac{a}{20}}+1} \right)$

$R_2 = 2\cdot \qty{50}{\ohm} \cdot \left( \frac{10^{\frac{a}{20}}}{10^{\frac{a}{10}}-1} \right)$

<webonly>
[include:applet_daempfungsglied]
</webonly>

</indepth>

