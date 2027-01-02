Un convertisseur de tension est nécessaire chaque fois qu’une tension électrique doit être convertie en une autre tension. En radioamateurisme, cela peut par exemple être la génération de $\qty{5}{\volt}$ pour un microcontrôleur à partir d’une alimentation de $\qty{13,8}{\volt}$ ou l’alimentation d’un ordinateur portable avec $\qty{19}{\volt}$ à partir d’une batterie de $\qty{12}{\volt}$. De tels circuits sont appelés convertisseurs DC/DC. Si la tension est augmentée, on parle d’un convertisseur Step-UP (hacheur élévateur) ; si elle est abaissée, d’un convertisseur Step-DOWN (hacheur abaisseur).

Toute conversion de tension engendre des pertes. C’est pourquoi la puissance délivrée est toujours inférieure à la puissance fournie. Le rapport entre la puissance de sortie et la puissance d’entrée est appelé rendement $\eta$ :

$ \eta = \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}} $

Pour les questions suivantes, la formule de puissance $P = U \cdot I$ doit être appliquée pour calculer la puissance d’entrée et de sortie. Ensuite, le rendement peut être déterminé.

[question:AB213]
[question:AB214]

<indepth>
[photo:300:StepUpWandler: Convertisseur abaisseur et élévateur (Buck-Boost). Ici réglé comme convertisseur élévateur de $\qty{7,2}{\volt}$ à $\qty{24}{\volt}$]
Ce convertisseur Buck-Boost peut être réglé de $\qty{0,5}{\volt}$ à $\qty{25}{\volt}$ en sortie. La puissance maximale est de $\qty{25}{\watt}$. Comme le rendement est très élevé, les transistors de commutation n’ont pas besoin de radiateur. Le mode de fonctionnement abaisseur (Step Down = Buck Mode) ou élévateur (Step Up = Boost Mode) peut être activé avec le petit interrupteur de droite.
</indepth>