Nous avons déjà rencontré des antennes multibandes qui sont résonantes sur plusieurs bandes de manière ciblée, par exemple l'antenne alimentée à l'extrémité avec un transformateur 1:49. Revenons à notre exemple de la section [sec:strom_spannung_speisung_2] : un dipôle demi-onde alimenté au centre peut, en principe, être résonant sur des multiples impairs de sa fréquence fondamentale, en plus de celle-ci. Par exemple, un dipôle conçu pour la bande des $\qty{80}{\meter}$ avec une fréquence fondamentale de $\qty{3,5}{\mega\hertz}$ présente des résonances supplémentaires approximativement à $\qty{10,5}{\mega\hertz}$ et $\qty{17,5}{\mega\hertz}$.

Pour les multiples pairs de la fréquence fondamentale, par exemple à $\qty{7}{\mega\hertz}$ ou $\qty{14}{\mega\hertz}$, le point d'alimentation central présente au contraire un minimum de courant et donc une impédance élevée. Ces fréquences ne sont donc pas directement utilisables sur un dipôle simple alimenté au centre. Une possibilité pour créer délibérément des résonances supplémentaires sur de telles fréquences est le *dipôle à circuit bouchon*, également appelé *dipôle à trappes*.

Dans un dipôle à circuit bouchon, chaque moitié du dipôle contient au moins un circuit oscillant parallèle composé d'une bobine et d'un condensateur. Un tel circuit oscillant est appelé *trappe* (de l'anglais « trap », piège). Un circuit oscillant parallèle présente une haute impédance à sa fréquence de résonance (voir la figure [ref:a_sperrkreis]). Il agit alors comme un *circuit bouchon* et empêche largement le courant de circuler dans la partie plus externe du dipôle. Ainsi, le même dipôle peut avoir différentes longueurs électriques sur plusieurs bandes de fréquence.

<margin>
[picture:1036:a_sperrkreis:Réponse en fréquence qualitative d'un circuit oscillant parallèle (circuit bouchon)]
</margin>

[question:AG109]
[question:AG110]

---

L'effet d'une trappe sur le dipôle dépend de la façon dont la fréquence de fonctionnement se situe par rapport à sa fréquence de résonance $f_\mathrm{res}$.

* À $f=f_\mathrm{res}$, le circuit oscillant parallèle présente une haute impédance et agit comme un circuit bouchon. La partie externe du dipôle est ainsi largement séparée de la partie interne.
* À $f<f_\mathrm{res}$, l'effet inductif de la trappe prédomine. Elle agit de manière similaire à une bobine d'allongement et allonge électriquement le radiateur.
* À $f>f_\mathrm{res}$, l'effet capacitif de la trappe prédomine. Cela raccourcit électriquement le radiateur.

<margin>
Dans cette applet, on peut étudier l'effet d'une trappe sur un dipôle pour différentes fréquences :

[include:applet_traps]
</margin>

Le cas de résonance est particulièrement illustratif. Lorsque le dipôle fonctionne à la fréquence de résonance de la trappe (par exemple $\qty{7,05}{\mega\hertz}$ dans notre figure), le circuit oscillant parallèle présente une haute impédance. Par conséquent, peu de courant circule dans la partie externe du dipôle. Le dipôle se comporte approximativement comme s'il se terminait à la position de la trappe.

[question:AG112]

Cette relation peut être utilisée pour concevoir un dipôle double bande. Pour la bande de fréquence la plus élevée, la distance entre les deux trappes détermine essentiellement la longueur effective du dipôle. À cette fréquence, les sections de fil externes sont largement isolées par l'effet bouchon des trappes, comme si elles n'étaient pas présentes, et le dipôle se comporte comme un dipôle plus court.

[question:AG116]

---

En revanche, si le dipôle fonctionne à une fréquence *inférieure* à la fréquence de résonance de la trappe (par exemple $\qty{3,5}{\mega\hertz}$ dans notre figure), le circuit oscillant n'est plus à haute impédance. Son effet inductif prédomine. La trappe agit ainsi de manière similaire à une bobine d'allongement et allonge électriquement le dipôle. Cela permet d'utiliser l'ensemble du dipôle, y compris les sections de fil externes, pour une bande de fréquence plus basse.

[question:AG111]

---

Pour une fréquence *supérieure* à la fréquence de résonance, c'est l'effet capacitif de la trappe qui prédomine. La trappe agit ainsi en raccourcissant électriquement et peut même être résonante sur, par exemple, $\qty{14}{\mega\hertz}$. Cet effet doit également être pris en compte lors du dimensionnement d'un dipôle à circuit bouchon.

[question:AG113]

---

En utilisant plusieurs paires de trappes, on peut construire des dipôles pour encore plus de bandes de fréquence. Les trappes pour les fréquences les plus élevées sont placées le plus à l'intérieur, car la longueur effective du dipôle nécessaire est la plus courte.

La trappe la plus interne est donc accordée sur la fréquence la plus élevée prévue. La paire de trappes suivante, plus à l'extérieur, est accordée sur la fréquence immédiatement inférieure, et ainsi de suite. Plus la fréquence de fonctionnement est basse, plus de parties du dipôle deviennent actives.

[question:AG115]
[question:AG114]

Les trappes ne sont pas utilisées uniquement dans les antennes dipôles. Dans les antennes directives comme les antennes Yagi, des circuits bouchons peuvent également être utilisés dans les éléments individuels pour rendre l'antenne utilisable sur plusieurs bandes de fréquence.
