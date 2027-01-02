<margin>
[picture:804:mischer_linear_vs_nichtlinear:Résistance linéaire et diode non linéaire]
</margin>


Les composants et les modules peuvent se comporter de manière *linéaire* ou *non linéaire*. Pour un composant linéaire, la grandeur de sortie est proportionnelle à la grandeur d'entrée. Une résistance idéale possède par exemple une caractéristique linéaire. En revanche, la caractéristique d'une diode est non linéaire (cf. figure [ref:mischer_linear_vs_nichtlinear]).

Pour un processus de mélange, un comportement purement linéaire ne suffit pas. Si plusieurs signaux sont transmis par un circuit linéaire, ils peuvent certes être amplifiés, atténués ou additionnés, mais ils ne s'influencent pas mutuellement. Aucune nouvelle composante fréquentielle n'est ainsi créée.

Pour qu'un mélange puisse avoir lieu, les signaux d'entrée doivent être liés entre eux. Cela peut se produire par exemple grâce à la caractéristique non linéaire d'une diode ou d'un transistor. Une autre possibilité fréquemment utilisée consiste à commuter rapidement le signal d'entrée à l'aide du signal de l'oscillateur, c'est-à-dire à l'allumer et à l'éteindre ou à inverser sa polarité. Une telle opération de commutation n'est pas non plus un processus linéaire et provoque la liaison des deux signaux.

C'est précisément cette propriété qui est exploitée de manière ciblée dans un mélangeur. C'est pourquoi les étages mélangeurs fonctionnent avec des composants non linéaires ou avec des circuits dans lesquels des transistors ou des diodes sont commutés par le signal de l'oscillateur.
En pratique, cependant, de nombreux produits de mélange indésirables d'ordre supérieur se forment également, qui doivent être spécifiquement supprimés par des mesures techniques telles que le filtrage.

[question:AF212]

L'objectif d'un mélangeur est qu'à sa sortie, seuls les produits de mélange souhaités apparaissent idéalement, et que les produits de mélange indésirables ainsi que les signaux d'entrée soient supprimés au maximum.

On atteint le mieux cet objectif à l'aide d'un soi-disant mélangeur équilibré. Celui-ci est construit avec 4 diodes ou transistors en circuit en anneau (cf. applet dans l'approfondissement). Grâce à sa structure symétrique, les signaux d'entrée sont supprimés au maximum en sortie. D'autres formes de mélangeurs, comme par exemple le mélangeur à double diode, le mélangeur à double transistor ainsi que le mélangeur additif à diodes, conduisent toujours également l'un des signaux d'entrée vers la sortie en raison de leur structure asymétrique.

<indepth>
Fonctionnement d'un mélangeur en anneau :

L'oscillateur local ($U_2$ dans le schéma) commute toujours deux diodes opposées en conduction pendant une demi-onde, tandis que les deux autres diodes sont bloquées. Dans la demi-onde suivante de l'oscillateur local, les conditions s'inversent exactement. Pour cela, l'amplitude de l'oscillateur local ($U_2$) doit être suffisamment élevée pour que les diodes puissent être suffisamment pilotées pendant les demi-ondes positive et négative.

Ainsi, l'anneau de diodes fonctionne comme un inverseur de polarité pour le signal présent à l'entrée ($U_1$).
Pour obtenir un bon résultat de mélange concernant les produits de mélange indésirables et la suppression du signal d'entrée, son amplitude doit être nettement inférieure à l'amplitude de l'oscillateur local.
Des valeurs optimales sont atteintes par les soi-disant mélangeurs en anneau à haut niveau, dont le niveau LO se situe à $\qty{10}{\milli\watt}$ et plus.

<webonly>
[include:applet_ringmodulator]
</webonly>
<latexonly>
[picture:805:mischer_ringmischer:Mélangeur équilibré, mélangeur en anneau ou encore modulateur en anneau]
</latexonly>
</indepth>

<tip>
Il est important de pouvoir distinguer le mélangeur en anneau d'un circuit redresseur à diodes, qui lui ressemble beaucoup, par le fait que dans le mélangeur en anneau, les diodes sont connectées en série en anneau (la cathode de chacune étant connectée à l'anode de la diode suivante). Dans le redresseur, en revanche, ce sont toujours 2 cathodes et 2 anodes qui sont connectées.
</tip>
  
Le mélangeur équilibré, également appelé mélangeur en anneau ou modulateur en anneau, est le mieux adapté pour supprimer les signaux de sortie indésirables.

[question:AF213]
[question:AF214]
