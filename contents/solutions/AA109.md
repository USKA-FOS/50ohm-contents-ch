# Données
Puissance de sortie de l'émetteur : $p_\text{Sender, Ausgang} = \qty{1}{\watt}$  
Gain : $g_\text{Endstufe} = \qty{10}{\dezibel}$  

# Méthode de résolution
Nous utilisons la formule $\unit{\dBm}$ du recueil de formules (niveau, niveau de puissance et niveau de tension) :  
$ p = 10 \cdot \log_{10}\left(\frac{P}{\qty{1}{\milli\watt}}\right)\unit{\dBm}$ 
et calculons ainsi le niveau d'entrée de l'étage final :
$ p_\text{Endstufe, Eingang} = 10 \cdot \log_{10}\left(\frac{p_\text{Sender, Ausgang}}{\qty{1}{\milli\watt}}\right)\unit{\dBm}= 10 \cdot \log_{10}\left(\frac{\qty{1}{\watt}}{\qty{10^{-3}}{\watt}}\right)\unit{\dBm} \\ = 10 \cdot \log_{10}\left(10^{3}\right)\unit{\dBm}= 10 \cdot \qty{3}{\dBm}\\ = \qty{30}{\dBm}$ 
Le niveau de sortie s'obtient ensuite par simple addition :
$ p_\text{Ausgang} = p_\text{Eingang} + g_\text{Verstärkung} = \qty{30}{\dBm} + \qty{10}{\dB} = \qty{40}{\dBm}$

# Raccourci
Ceux qui ont un peu travaillé avec les logarithmes et le tableau des ressources peuvent calculer la solution mentalement.  
$\qty{1}{\watt}$ correspond à $\qty{1000}{\milli\watt}$, soit à $\qty{30}{\dBm}$ ; en ajoutant le gain de $\qty{10}{\dezibel}$, on obtient $\qty{40}{\dBm}$.