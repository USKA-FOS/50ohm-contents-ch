La méthode la plus simple de détection d'erreur est réalisée en ajoutant un bit supplémentaire, le bit de contrôle. Il est aussi appelé *bit de parité*. Il existe deux variantes de cette procédure. Avec la *parité paire*, la valeur de ce bit est choisie pour chaque bloc de manière à ce que le nombre de bits à $\num{1}$ soit toujours pair. Avec la *parité impaire*, en revanche, le nombre doit toujours être impair. L'émetteur et le récepteur doivent s'accorder avant la transmission sur la variante à utiliser.

<indepth>
Supposons que nous voulions transmettre l'octet suivant avec parité paire :

[picture:677:byte:Un octet]

Nous comptons 5 uns, donc un nombre impair. Le bit de contrôle doit donc être mis à $\num{1}$ pour obtenir un nombre pair de uns :

[picture:678:even_parity:L'octet avec bit de parité paire]

Si une erreur de transmission modifie *un* bit (de $\num{1}$ à $\num{0}$ ou inversement), alors le nombre de uns devient impair. Le récepteur détecte ainsi qu'une erreur est survenue.

Un autre exemple suit ici :

[picture:679:even_parity_2:Octet avec parité paire]

Dans l'octet original, nous comptons 4 uns, ce qui correspond à un nombre pair. Nous devons donc insérer un $\num{0}$ comme bit de contrôle.
</indepth>

Cette méthode atteint rapidement ses limites, notamment lorsque plus d'une erreur se produit lors de la transmission. Si deux bits sont modifiés lors de la transmission, le nombre de uns reste pair. Le récepteur ne peut plus détecter que des erreurs sont survenues. Si trois erreurs se produisent lors de la transmission, le nombre de uns redevient impair, et le récepteur détecte qu'une erreur est survenue.

La parité impaire fonctionne en principe de la même manière, avec une seule différence : le nombre de uns ne doit pas être pair, mais toujours impair. Pour la parité impaire, comme pour la parité paire, seule une quantité impaire de bits transmis incorrectement est détectée. En revanche, une transmission sans erreur ne peut être distinguée d'un nombre pair d'erreurs.

[question:AE411]
[question:AE412]

Pour détecter les erreurs multi-bits, on peut ajouter d'autres bits de contrôle. Cela fonctionne très bien pour des messages de longueur fixe. Si la longueur des données est variable, on utilise souvent des méthodes spéciales de somme de contrôle comme la *vérification de redondance cyclique (CRC)*, qui détecte les erreurs jusqu'à une certaine probabilité résiduelle. Des procédures similaires se rencontrent aussi dans la vie quotidienne, par exemple sur les numéros de carte d'identité ou l'IBAN.

[question:AE410]
