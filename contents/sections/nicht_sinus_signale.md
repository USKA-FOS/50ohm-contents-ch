Un signal idéal purement sinusoïdal ne contient que son *onde fondamentale*, également appelée *1<sup>re</sup> harmonique*. Dès qu’un signal s’écarte ne serait-ce que légèrement de la forme sinusoïdale, il contient des *multiples entiers* de sa fréquence fondamentale, appelés *harmoniques supérieures ou harmoniques*. Il est ici important de distinguer les deux termes harmoniques supérieures et harmoniques.

La figure [ref:zusammenhang_oberwellen_harmonische] et le tableau [ref:a_harmonische] montrent la relation entre les harmoniques supérieures et les harmoniques, qu’il suffit de mémoriser une fois. La 1<sup>re</sup> harmonique supérieure correspond ici à la 2<sup>e</sup> harmonique de la fréquence fondamentale et se situe à la fréquence double de celle-ci. La 2<sup>e</sup> harmonique supérieure correspond à la 3<sup>e</sup> harmonique de la fréquence fondamentale et se situe à la fréquence triple de celle-ci. Selon ce principe, toutes les harmoniques et harmoniques supérieures sont rapportées à la fréquence fondamentale et numérotées avec un nombre d’ordre $N$.

<margin>
[picture:869:zusammenhang_oberwellen_harmonische:Relation entre les harmoniques supérieures et les harmoniques]

| l: Multiple de la fréquence fondamentale | l: Harmonique | l: Harmonique supérieure |
| $f_0$ | 1 | – |
| $2 \cdot f_0$ | 2 | 1 |
| $3 \cdot f_0$ | 3 | 2 |
| $4 \cdot f_0$ | 4 | 3 |
[table:a_harmonische:Harmoniques et harmoniques supérieures]
</margin>

<indepth>
Selon le type de distorsion d’un signal, son spectre de fréquences contient proportionnellement plus d’harmoniques supérieures paires ou impaires. Les signaux rectangulaires, qui se forment par exemple par surmodulation d’étages amplificateurs (les pics d’amplitude sont alors limités et aplatis), contiennent des harmoniques impaires, c’est-à-dire des harmoniques supérieures paires.

<webonly>
[include:applet_rectangle]

Aux points de discontinuité, l’approximation de Fourier montre le phénomène dit de Gibbs : même avec un très grand nombre d’harmoniques, de petites oscillations de dépassement et de sous-dépassement y subsistent.
</webonly>

Les signaux en dents de scie contiennent à la fois des harmoniques paires et impaires.
</indepth>

[question:AB403]
[question:AB401]
[question:AB402]

Si la fréquence fondamentale d’un signal est connue, la fréquence de la $N$-ième harmonique s’obtient en multipliant la fréquence fondamentale par le nombre d’ordre $N$ :

$f_N = N \cdot f_0$

Pour la $N$-ième harmonique supérieure, on a en revanche :

$f_\mathrm{harmonique supérieure,N} = (N+1)\cdot f_0$

[question:AJ201]
[question:AJ205]
[question:AJ202]
[question:AJ206]

Même si un signal apparaît d’abord sinusoïdal sur l’oscilloscope, il peut néanmoins contenir des composantes d’harmoniques supérieures (ou d’harmoniques de la fréquence fondamentale) significatives. Pour pouvoir évaluer quantitativement et qualitativement la part d’harmoniques supérieures d’un signal, on a besoin d’un *analyseur de spectre*, qui peut représenter le signal dans le domaine fréquentiel (frequency-domain) et afficher les valeurs d’amplitude des différentes harmoniques supérieures sur une échelle logarithmique, de sorte que leurs contributions au signal total soient mesurables.

[question:AI615]
[question:AI614]
