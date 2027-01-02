Toutes les antennes ne présentent pas exactement l'impédance requise à leur point d'alimentation pour être connectées à une ligne d’alimentation ou à un émetteur spécifique. Si l'impédance s'écarte par exemple des $\qty{50}{\ohm}$ habituels, elle doit être adaptée en conséquence pour que la puissance HF puisse être transmise avec le moins de pertes possible. Pour cela, l'impédance existante est *transformée* en une autre impédance souhaitée. On appelle cela la *transformation d'impédance* ou *adaptation d'impédance*.

Il existe différentes possibilités pour l'adaptation d'impédance ou la transformation d'impédance. On utilise fréquemment par exemple :

* des transformateurs,
* des lignes $\frac{\lambda}{4}$ ou
* des réseaux d'adaptation composés de bobines et de condensateurs.

Nous avons déjà rencontré les transformateurs avec l'antenne alimentée à l'extrémité avec un transformateur 1:49 (Un-Un). Dans ce qui suit, nous examinons donc deux autres possibilités plus en détail : la transformation d'impédance avec des lignes $\frac{\lambda}{4}$ de la section précédente et l'adaptation avec des réseaux LC. Regardons d'abord à nouveau les lignes de transformation. Ici, peu importe d'ailleurs que nous utilisions une ligne d’alimentation symétrique ou un câble coaxial asymétrique, la transformation fonctionne dans les deux cas :

Avec une ligne dont la longueur électrique est de $\lambda/4$, les résistances actives qui sont inférieures à l'impédance caractéristique de la ligne sont transformées en résistances supérieures à l'impédance caractéristique de la ligne. Inversement, les résistances actives supérieures à l'impédance caractéristique de la ligne sont transformées en résistances inférieures à l'impédance caractéristique. On utilise cette propriété par exemple pour adapter des antennes à haute impédance à un système à basse impédance ($\qty{50}{\ohm}$).

[question:AG410]
[question:AG409]

Cependant, avec une longueur de ligne de $\lambda/2$, l'effet s'annule, de sorte qu'aucune transformation d'impédance ne se produit.

[question:AG412]
[question:AG416]

Pour les questions suivantes, rappelons-nous qu'un dipôle demi-onde est alimenté en courant (basse impédance) et qu'un dipôle onde entière est alimenté en tension (haute impédance).

[question:AG413]
[question:AG414]
[question:AG415]

Si l'on souhaite transformer vers une valeur de résistance spécifique, l'impédance caractéristique nécessaire est obtenue à partir de la moyenne géométrique de la résistance de charge $Z_\mathrm{A}$ et de la résistance d'alimentation souhaitée $Z_\mathrm{E}$ à l'autre extrémité du câble :

$Z = \sqrt{Z_\mathrm{E} \cdot Z_\mathrm{A}}$

[question:AG417]
[question:AG418]

---

Cependant, des bobines et des condensateurs sont également souvent utilisés pour l'adaptation d'impédance. On trouve souvent le filtre dit en Pi, qui, outre son effet de passe-bas, entraîne une transformation d'impédance. En conséquence, un tel filtre en Pi peut également être utilisé comme accordeur d’antenne.

<indepth>
*Le nom « filtre en Pi »* provient de la disposition des composants dans le schéma, qui rappelle la lettre grecque $\pi$, et n'a rien à voir avec le nombre Pi $\pi$.
</indepth>

[question:AG406]