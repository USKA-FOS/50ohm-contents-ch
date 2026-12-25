Pour un dipôle demi-onde alimenté au centre et résonnant dans l'espace libre, l'impédance d'alimentation idéalisée est d'environ $\qty{73,1}{\ohm}$, soit approximativement $\qty{75}{\ohm}$. Cette valeur est certes déjà du même ordre de grandeur que les $\qty{50}{\ohm}$ souhaités, mais ne coïncide pas exactement avec eux. Si un tel dipôle est alimenté directement par une ligne d’alimentation de $\qty{50}{\ohm}$, il en résulte donc une légère désadaptation. Pour un transfert de puissance optimal ou un ROS aussi faible que possible, une adaptation peut donc également être judicieuse pour un dipôle. Ce principe s'applique également en général pour des hauteurs de montage d'environ une longueur d’onde ou plus, l'impédance d'alimentation réelle pouvant légèrement varier en fonction de l'épaisseur du fil, de l'environnement et de la hauteur de montage, comme nous allons le voir.

<margin>
[picture:788:e_fusspunktimpedanz_dipol:Impédance au point d'alimentation d'un dipôle en fonction de la hauteur de montage (Simulée avec NECPP)]
</margin>

[question:EG207]

En raison de l'interaction avec le sol pour des hauteurs de montage plus faibles, l'impédance d'alimentation d'un dipôle alimenté au centre se situe entre $\qty{40}{\ohm}$ et $\qty{90}{\ohm}$, comme illustré dans la figure [ref:e_fusspunktimpedanz_dipol].

[question:EG208]
[question:EG209]

Si un dipôle est réalisé en dipôle replié, la tension appliquée double en raison des sections d'antenne connectées en série mais partiellement parallèles, et le courant nécessaire est divisé par deux. Cela correspond à un quadruplement de l'impédance d'alimentation. C'est pourquoi un dipôle replié a une impédance au point d'alimentation d'environ $\qty{240}{\ohm}$ à $\qty{300}{\ohm}$.

[question:EG210]

---

Pour une antenne Groundplane, en revanche, une des branches du dipôle est supprimée et remplacée par une terre de résistance aussi faible que possible. On obtient ainsi une résistance d'alimentation de $\frac{\qty{73,1}{\ohm}}{2} \approx \qty{37}{\ohm}$, ce qui correspond à la moitié de la résistance d'alimentation d'un dipôle dans l'espace libre. Pour les antennes Groundplane avec des radiaux inclinés vers le bas à $\qty{45}{\degree}$, grâce au rayonnement supplémentaire des radiaux, la résistance d'alimentation est d'environ $\qty{50}{\ohm}$, de sorte qu'aucune adaptation supplémentaire n'est nécessaire pour les câbles coaxiaux usuels. C'est pourquoi l'impédance au point d'alimentation d'une Groundplane se situe entre $\qty{30}{\ohm}$ et $\qty{50}{\ohm}$.

<indepth>
En cas de mauvaise mise à la terre ou d'interaction avec le sol, une antenne Groundplane peut également présenter une résistance d'alimentation supérieure à $\qty{37}{\ohm}$ même avec des radiaux posés horizontalement (par exemple sur la surface de la terre). La résistance supplémentaire résulte alors des pertes dans le sol.
</indepth>

[question:EG211]