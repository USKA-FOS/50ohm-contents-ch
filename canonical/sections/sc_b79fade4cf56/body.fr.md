Dans la section [sec:uebertragungsleitungen_2], nous avons déjà fait connaissance avec la ligne d’alimentation bifilaire, également appelée ligne bifilaire (voir la figure [ref:a_huenerleiter]). Elle est constituée de deux conducteurs parallèles. Les lignes bifilaires, lorsqu’elles sont alimentées et chargées de manière symétrique, présentent également une distribution symétrique du courant et de la tension. Cela signifie qu’à un point donné, le courant et la tension sur les deux conducteurs ont la même valeur absolue mais des signes opposés, comme illustré dans la figure [ref:a_zweidrahtleitung].

<margin>
[photo:324:a_huenerleiter:Ligne bifilaire, également appelée ligne à deux fils]
</margin>

Les courants sur les deux conducteurs circulent donc à chaque instant dans des directions opposées. On parle de *courants différentiels*. Les champs électromagnétiques générés par les deux conducteurs agissent ainsi largement l’un contre l’autre à plus grande distance et s’annulent en grande partie. Une ligne bifilaire exploitée de manière symétrique rayonne donc très peu.

<margin>
[picture:1107:a_zweidrahtleitung:Distribution du courant et de la tension sur une ligne bifilaire]
</margin>

Si la ligne d’alimentation n’est pas parfaitement symétrique, des *courants de mode commun* peuvent apparaître. Dans ce cas, une partie du courant circule sur les deux conducteurs dans la même direction. Les champs générés par ces courants ne s’annulent pas mutuellement. La ligne d’alimentation peut alors elle-même agir comme une antenne et rayonner de l’énergie haute fréquence. De telles composantes de mode commun peuvent par exemple se produire lorsqu’un dipôle n’est pas construit exactement de manière symétrique, lorsqu’une antenne ou une charge asymétrique est connectée, ou lorsque la transition entre une antenne symétrique et une ligne d’alimentation asymétrique n’est pas découplée par un balun approprié ou une self de mode commun.

[question:AG312]

De plus, dans le champ proche d’autres câbles ou appareils électriques, un couplage électromagnétique plus important peut survenir. C’est pourquoi les lignes d’alimentation à l’intérieur des bâtiments sont généralement blindées, par exemple sous forme de câble coaxial. Dans un câble coaxial, les champs électromagnétiques du mode différentiel se trouvent en grande partie entre le conducteur intérieur et la tresse. Cela réduit à la fois le rayonnement de la ligne d’alimentation et le couplage des perturbations externes.

[question:AG301]

En tant que câble blindé, le câble coaxial est une solution appropriée, que nous avons déjà rencontré dans les sections [sec:uebertragungsleitungen] et [sec:uebertragungsleitungen_2]. Les câbles coaxiaux existent dans de nombreuses variantes. La question suivante examine les *propriétés haute fréquence* des câbles coaxiaux, c’est-à-dire leurs propriétés électriques concernant les hautes fréquences. Il s’agit essentiellement :

* de l’impédance caractéristique,
* de l’affaiblissement du câble et du
* facteur de vélocité,

que nous allons examiner de plus près maintenant. Le rayon de courbure, en revanche, est une propriété mécanique qui indique à quel point le câble peut être plié dans une courbe. La perte de retour indique le nombre de réflexions présentes, ce qui dépend de la charge connectée à une ligne et n’est donc pas une propriété du câble.

[question:AG303]

Le facteur de vélocité est déterminé par le diélectrique / matériau isolant situé entre le conducteur intérieur et le conducteur extérieur. C’est là que se trouve la majeure partie de l’onde électromagnétique transmise par le câble. Le choix du diélectrique détermine la vitesse à laquelle une onde peut se propager dans le câble. La vitesse de propagation dans le câble coaxial est inférieure à la vitesse de la lumière dans l’espace libre. Les matériaux courants pour le diélectrique sont le polyéthylène (PE) et le téflon (PTFE). La mousse crée en quelque sorte un mélange avec l’air, ce qui réduit l’affaiblissement du câble.

[question:AG314]
[question:AG302]

La vitesse de propagation réduite par le diélectrique se traduit par le facteur de vélocité, qui indique de quelle longueur un câble doit être raccourci mécaniquement pour avoir une certaine longueur électrique (par exemple, un quart de longueur d’onde). Pour le facteur de vélocité, nous trouvons dans le recueil de formules la relation suivante :

$k_\mathrm{v} = \frac{L_\mathrm{G}}{L_\mathrm{E}} = \frac{1}{\sqrt{\epsilon_\mathrm{r}}}$

Ici, $k_\mathrm{v}$ est le facteur de vélocité, $L_\mathrm{G}$ la longueur géométrique (« mécanique ») et $L_\mathrm{E}$ la longueur électrique. La permittivité relative $\epsilon_\mathrm{r}$ dépend du diélectrique utilisé. Pour le polyéthylène (PE) non expansé, nous pouvons extraire du recueil de formules une permittivité relative de $\num{2,29}$.

[question:AG317]
