Dans chaque appareil radio, une ou plusieurs stabilisations de tension sont présentes, car la tension d'entrée, surtout dans les appareils alimentés par batterie, peut fluctuer et alors des modules sensibles, comme les oscillateurs, changeraient leur fréquence.

Les stabilisations de tension existent en 3 variantes :
1. *Circuit avec diode Zener*
2. *Régulateurs linéaires de tension*
3. *Régulateurs de tension fixes* dans un circuit intégré

Le *circuit avec diode Zener* (voir figure [ref:a_stab_z_diode]) représente un circuit très simple pour stabiliser la tension de sortie, car la diode Zener peut maintenir la tension de sortie stable dans certaines limites.

La diode Zener est toujours utilisée avec une résistance en série et en polarisation inverse ($-U_Z$). Les diodes Zener avec des tensions de claquage $U_Z$ à partir de $\qty{5}{\volt}$ présentent une caractéristique très raide (voir figure [ref:a_z_diode_kennlinie]) et conviennent donc très bien à la stabilisation de tension. Le rendement du circuit est très faible, car les pertes dans la résistance en série $R_V$ et dans la diode Zener doivent être prises en compte.

<margin>
[picture:323:a_stab_z_diode:Stabilisation de tension avec diode Zener]
[picture:862:a_z_diode_kennlinie:Caractéristique d'une diode Zener]
</margin>

La solution de la tâche suivante est un peu plus complexe. D'abord, la puissance de sortie est déterminée à partir de la résistance de charge et du courant de charge. Ensuite, on calcule la puissance d'entrée absorbée à partir de la tension d'alimentation ainsi que de la somme du courant de charge et du courant de la diode Zener. Le rendement résulte alors du rapport de la puissance délivrée à la puissance absorbée.

[question:AD321]

---

Les *régulateurs linéaires de tension* stabilisent la tension de sortie en faisant fonctionner un transistor de puissance comme une résistance variable qui forme, avec la résistance de charge, un diviseur de tension.

<margin>
[picture:1079:a_diskrete_pannungsstabilisierung:Stabilisation de tension à construction discrète]
</margin>

Dans la question suivante, une stabilisation de tension discrète avec transistor série est représentée. Une tension de référence de $\qty{5,6}{\volt}$ est générée à la base du transistor via une diode Zener. Le potentiel de l'émetteur est, en état de fonctionnement d'un transistor au silicium, inférieur d'environ $\qty{0,6}{\volt}$ au potentiel de base. La tension de sortie régulée se situe alors à environ $\qty{5}{\volt}$.

Le courant de charge circule également à travers le transistor, ce qui le fait chauffer beaucoup avec un courant de charge élevé. Les transistors dits série sont donc toujours montés sur un dissipateur thermique dans les stabilisations de tension à régulation linéaire.

<margin>
[photo:246:a_Längstransistor 2N3055 auf Kühlkörper:Le transistor série dans une alimentation à régulation linéaire doit supporter de grandes puissances dissipées et est donc monté sur un dissipateur thermique.]
</margin>

[question:AD315]

La puissance dissipée $P_V$ résulte de la différence entre $P_{\mathrm{in}}$ et $P_{\mathrm{out}}$. Avec la formule de puissance $P = U \cdot I$, la puissance dissipée peut être calculée.

[question:AD319]

Pour les régulateurs linéaires de tension, le rendement est souvent très faible en raison du principe de fonctionnement. Il y a une question sur le rendement, qui peut être résolue avec la formule connue ci-dessus $\eta = \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}}$.

[question:AD320]

---

Outre la diode Zener et le régulateur linéaire, il existe aussi des *régulateurs de tension fixes* dans un circuit intégré. Les régulateurs de tension fixes fonctionnent comme des régulateurs linéaires avec transistor série et contiennent une source de référence de tension très précise ainsi qu'une régulation électronique optimale. Même si la tension d'entrée fluctue fortement (par exemple $\qty{\pm 2}{\volt}$), du côté de la charge, la variation de tension n'est mesurable que dans la gamme des millivolts. Les condensateurs des deux côtés du régulateur de tension fixe doivent être choisis selon les spécifications du fabricant, sinon des oscillations indésirables peuvent survenir dans le comportement de régulation du circuit.

<margin>
[picture:200:a_Festspannungsregler:Régulateur de tension fixe]
</margin>

---

Un régulateur de tension fixe maintient sa tension de sortie largement constante tant que la tension d'entrée est suffisamment supérieure à la tension de sortie. La tension de sortie reste donc presque inchangée, même si la tension d'entrée fluctue.

[question:AD316]
[question:AD317]

<tip>
Pour que le circuit de régulation interne fonctionne de manière optimale, la tension d'entrée des régulateurs de tension fixes standard (par exemple type 7812 pour une tension fixe de $\qty{12}{\volt}$) doit être d'environ $\qty{3}{\volt}$ supérieure à la tension de sortie, donc au moins $\qty{15}{\volt}$. Il existe des régulateurs de tension fixes pour lesquels la tension d'entrée ne doit être supérieure que de $\qty{1}{\volt}$ à la tension de sortie. Ces régulateurs s'appellent régulateurs de tension à faible chute de tension (Low-Drop).
</tip>

---

Pour résoudre la tâche suivante, nous utilisons à nouveau la relation connue : La puissance dissipée $P_V$ du régulateur de tension fixe résulte de la différence entre $P_{\mathrm{in}}$ et $P_{\mathrm{out}}$.

[question:AD318]

<tip>
La méthode de résolution commence par le calcul du courant de charge : $I_L$. Remarque : Le courant dans le conducteur de masse du régulateur de tension fixe est négligeablement faible et n'est donc pas pris en compte.
</tip>

<margin>
[photo:245:a_Festspannungsregler:Régulateur de tension fixe pour $\qty{5}{\volt}$, $\qty{12}{\volt}$ et $\qty{9}{\volt}$ sur dissipateur thermique]
</margin>