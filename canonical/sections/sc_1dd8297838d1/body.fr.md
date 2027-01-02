Les appareils radio doivent parfois être réaccordés, par exemple après des réparations ou lorsque des composants ont changé avec le vieillissement. Pour les récepteurs, le réaccordage comprend le contrôle des fréquences de l'oscillateur. On utilise généralement un fréquencemètre pour cela.

[question:EI501]

La figure [ref:e_frequenzzaehler1] montre l'affichage d'un fréquencemètre. Le trois en exposant tout à droite représente, comme sur certaines calculatrices, $\num{10^3}$. Le fréquencemètre mesure donc la fréquence $\qty{455}\cdot \qty{10^3}{\hertz}$ ou $\qty{455}{\kilo\hertz}$. Les appareils de mesure plus récents affichent directement le préfixe d'unité au lieu de la puissance de dix.

<margin>
[photo:187:e_frequenzzaehler1:Affichage d'un fréquencemètre indiquant $\qty{455}\cdot \qty{10^3}{\hertz}$]
</margin>

% Je (DL9MJ) l'ai supprimé pour des raisons de place
%<margin> 
%[photo:189:e_frequenzzaehler2:Multimètre affichant $\qty{455}{\kilo\hertz}$ en mode mesure de fréquence. Au-dessus apparaissent un symbole de batterie faible, l'humidité de l'air et la température. Ces valeurs n'ont rien à voir avec la mesure de fréquence.]
%</margin>

<indepth>
La fréquence $\qty{455}{\kilo\hertz}$ apparaît souvent comme fréquence intermédiaire dans les récepteurs à superhétérodyne et peut être mesurée lorsque le récepteur est accordé sur un signal fort.
</indepth>

---

Les instructions de réaccordage demandent souvent de régler une fréquence avec une précision donnée, par exemple $\pm\qty{10}{\hertz}$. Dans de tels cas, il est utile de se représenter la valeur de position de chaque chiffre. La puissance de dix affichée par l'appareil de mesure, c'est-à-dire pour $\qty{455}{\kilo\hertz}$ la valeur $\num{10^3}$ ou $\num{1000}$, s'applique toujours au chiffre directement avant la virgule. Le chiffre à gauche représente alors $\qty{10}{\kilo\hertz}$ ou $\qty{10^4}{\hertz}$ et le chiffre encore plus à gauche, dans l'exemple le quatre, représente $\qty{100}{\kilo\hertz}$ ou $\qty{10^5}{\hertz}$. Vers la droite, cela va dans l'autre sens.

 La figure [ref:e_frequenzzaehler_stellen] montre un exemple avec une fréquence plus élevée.
  
<margin>
[picture:793:e_frequenzzaehler_stellen:Cet affichage représente une fréquence en $\unit{\mega\hertz}$. C'est aussi la valeur de position du chiffre avant la virgule.]
</margin>

<attention>
Les entrées des fréquencemètres peuvent avoir une résistance interne élevée. Nous connaissons cela des voltmètres et des oscilloscopes. Il existe aussi des connexions de $\qty{50}{\ohm}$. Elles sont généralement particulièrement sensibles, et la valeur maximale de tension ou de puissance indiquée dans le manuel d'utilisation du fréquencemètre ne doit en aucun cas être dépassée.
</attention>

[question:EI502]
[question:EI503]

Les fréquencemètres sont conçus pour une plage de valeurs spécifique, par exemple de $\qty{100}{\kilo\hertz}$ à $\qty{2}{\giga\hertz}$. En dehors de cette plage, ils mesurent de manière imprécise ou pas du tout. Pour mesurer des fréquences plus élevées, on utilise des diviseurs de fréquence. Ils divisent la fréquence d'un signal appliqué à leur entrée par une valeur fixe et fournissent le résultat sous forme d'oscillation électrique à la sortie. On les appelle aussi prédiviseurs, car ils sont connectés entre l'objet à mesurer et le fréquencemètre.

<margin>
[picture:10108:e_frequenzteiler:Diviseur de fréquence entre l'objet à mesurer et le fréquencemètre]
</margin>

Souvent, les prédiviseurs divisent la fréquence par dix. Si l'on applique $\qty{2,4}{\giga\hertz}$ à l'entrée d'un tel diviseur 10:1, le fréquencemètre connecté derrière affichera $\qty{240}{\mega\hertz}$ (voir figure [ref:e_frequenzteiler]).

[question:EI504]
