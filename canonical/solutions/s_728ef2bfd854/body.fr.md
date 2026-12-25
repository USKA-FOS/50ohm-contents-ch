# Données
Gain : $g_\text{Verstärkung} = \qty{10}{\dezibel}$  
Puissance d’entrée : $P = \qty{1}{\watt}$ (La puissance de sortie de l’émetteur est la puissance d’entrée de l’étage final.)

# Méthode de résolution
Nous calculons le niveau d’entrée avec la formule $\unit{\dBW}$ du recueil de formules (niveau, niveaux de puissance et de tension) :  
$ p_\text{Eingang} = 10 \cdot \log_{10}\left(\frac{P}{\qty{1}{\watt}}\right)\unit{\dBW} = \qty{0}{\dBW}$  
Le niveau de sortie s’obtient ensuite par simple addition :
$ p_\text{Ausgang} = p_\text{Eingang} + g_\text{Verstärkung} = \qty{0}{\dBW} + \qty{10}{\dB} = \qty{10}{\dBW}$

# Raccourci
La tâche peut être résolue encore plus rapidement si l’on sait que $\log\left(1\right) = 0$ et donc que $\qty{1}{\watt} \rightarrow \qty{0}{\dBW}$. Ainsi, le niveau de sortie correspond exactement au gain de $\qty{10}{\dB}$.