# Données
Niveau de sortie : $p_\text{sortie} = \qty{20}{\dBW}$  

# Méthode de résolution
Nous utilisons la formule $\unit{\dBW}$ du recueil de formules (niveau, niveau de puissance et niveau de tension) :  
$ p = 10 \cdot \log_{10}\left(\frac{P}{\qty{1}{\watt}}\right)\unit{\dBW}$ 
et nous résolvons pour $P$ :
$P = \qty{1}{\watt}\cdot 10^{\frac{p}{\qty{10}{\dBW}}}$
Avec $p_\text{sortie}$ de l'énoncé du problème, la puissance de sortie est :
$P = \qty{1}{\watt}\cdot 10^{\frac{p_\text{sortie}}{\qty{10}{\dBW}}}= \qty{1}{\watt}\cdot 10^{\frac{\qty{20}{\dBW}}{\qty{10}{\dBW}}}= \qty{1}{\watt}\cdot 10^{2} = \qty{10^2}{\watt}$

# Raccourci
Ceux qui ont un peu travaillé avec les logarithmes et le tableau des aides savent que $\qty{20}{\dB} \rightarrow 100$ correspond et donc $\qty{20}{\dBW} \rightarrow \qty{100}{\watt} = \qty{10^2}{\watt} $ correspond.
