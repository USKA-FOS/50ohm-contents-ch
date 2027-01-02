Réparer ses propres appareils est pour beaucoup de radioamateurs une question d'honneur. Mais il ne faut pas, dans l'enthousiasme de l'action, oublier sa propre sécurité ni aggraver le dommage existant.

Chaque réparation commence par la recherche de la panne. Bien sûr, l'appareil est d'abord débranché du secteur. Ensuite, il peut être ouvert. Mais on n'est pas encore à l'abri d'un choc électrique. Les condensateurs de l'alimentation restent chargés même sans alimentation secteur.

En particulier avec les alimentations à découpage courantes aujourd'hui pour les étages finaux à transistors, la tension présente sur certaines bornes de condensateur est supérieure à la tension nominale du secteur. Avec les étages finaux à tubes, la tension est encore nettement plus élevée ! C'est mortel !

Sans intervention supplémentaire, la charge ne se dissiperait que progressivement. Pour plus de sécurité, on peut décharger les condensateurs. Les court-circuiter directement n'est pas une bonne idée. Avec cette méthode, un choc électrique mortel est tout à fait possible. Dans le cas le moins grave, les courants de court-circuit élevés peuvent détruire les condensateurs et d'autres composants et déclencher un incendie.

Avec une résistance isolée de haute valeur, la décharge est lente et sûre. La résistance doit être adaptée à la tension du condensateur et suffisamment puissante. La puissance au début de la décharge est déterminante : $P = \frac{U^2}{R}$. Avec $\qty{400}{\volt}$ et $\qty{100}{\kilo\ohm}$, cela fait $\qty{1,6}{\watt}$.

La durée de la décharge dépend de la capacité et de la résistance. Avec $\qty{470}{\micro\farad}$ et $\qty{100}{\kilo\ohm}$, la constante de temps est de $\qty{47}{\second}$. Après cinq constantes de temps, soit environ 4 minutes, le condensateur est pratiquement déchargé. *Ensuite, on vérifie par mesure qu'aucune tension n'est réellement plus présente !*

[question:AK201]

<tip>
Pour être vraiment en sécurité, on peut porter des gants isolants d'une classe de protection suffisante. Bien sûr, il faut n'utiliser que des outils isolés.
</tip>