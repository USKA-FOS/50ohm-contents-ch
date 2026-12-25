Si le récepteur détecte une erreur de transmission, par exemple à l’aide de bits de contrôle, il peut demander à l’émetteur de retransmettre les données. En revanche, avec la *correction d’erreurs par anticipation*, une nouvelle transmission est souvent inutile. Pour cela, des informations supplémentaires sont ajoutées aux données utiles, par exemple plusieurs bits de contrôle. Ainsi, le récepteur peut, sous certaines conditions, non seulement détecter qu’une erreur est survenue, mais aussi déterminer quel bit est erroné et le corriger. En anglais, cette méthode est appelée *Forward Error Correction* (FEC).

Le détail de son fonctionnement est illustré dans l’approfondissement ci-contre avec l’exemple d’un code de Hamming. La méthode exacte n’est pas exigible à l’examen.

[question:AE413]
[question:AE414]

<indepth>
Le code de Hamming est une méthode de correction d’erreurs utilisant plusieurs bits de parité. Supposons que nous voulions transmettre les $\num{11}$ bits de données suivants :

[picture:683:hamming1:Les 11 bits de données à transmettre]

Pour qu’une erreur sur un seul bit puisse non seulement être détectée mais aussi corrigée, nous devons pouvoir déterminer à quelle position l’erreur est survenue. Pour cela, nous examinons d’abord les positions des bits individuels et les nommons alphabétiquement :

[picture:682:hamming2:Dénomination alphabétique des positions de bits]

Nous réorganisons maintenant les bits de données et ajoutons quatre bits de parité supplémentaires $p_1$ à $p_4$ :

[picture:684:hamming3:Réorganisation avec quatre bits de parité supplémentaires]

Les quatre bits de parité vérifient différents groupes de bits qui se chevauchent :

[picture:685:hamming4:Quatre bits de parité dans le code de Hamming]

Chaque bit de parité sécurise un groupe spécifique :

[picture:686:hamming5:Les quatre groupes de contrôle]

Nous calculons maintenant le bit de parité correspondant pour chacun de ces groupes avec une *parité paire* :

[picture:687:hamming6:Bits de parité calculés (parité paire)]

Si une erreur sur un seul bit survient lors de la transmission, certaines vérifications de parité échouent. À partir de la combinaison des vérifications échouées, on peut déterminer à quelle position l’erreur s’est produite. Le bit erroné peut ensuite être inversé et ainsi corrigé.

Par exemple, si le bit $k$ devient un $\num{0}$ lors de la transmission, les quatre vérifications de parité $p_1$ à $p_4$ échouent. Seul le bit $k$ appartient aux quatre groupes vérifiés. L’erreur doit donc se situer au bit $k$.

En revanche, si une erreur survient sur le bit $a$, seules les vérifications de parité de $p_1$ et $p_2$ échouent, tandis que celles de $p_3$ et $p_4$ réussissent. À partir de ce motif, le récepteur peut identifier que le bit $a$ est erroné.

Une erreur dans un bit de parité lui-même peut aussi être détectée et corrigée. Par exemple, si $p_1$ est erroné, seule la vérification de parité associée à $p_1$ échoue, tandis que les vérifications de $p_2$, $p_3$ et $p_4$ réussissent. L’erreur doit donc se situer sur $p_1$.

Le code de Hamming présenté ici est conçu pour corriger une erreur sur un seul bit. Si plusieurs erreurs de bits surviennent simultanément, la position réelle de l’erreur ne peut plus être déduite de manière fiable à partir des vérifications de parité. Des codes de Hamming étendus peuvent, par exemple, détecter de manière sûre deux erreurs de bits survenant simultanément.
</indepth>