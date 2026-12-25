# Dati
Livello d’uscita: $p_\text{Ausgang} = \qty{20}{\dBW}$  

# Procedimento di soluzione
Utilizziamo la formula dei $\unit{\dBW}$ dalla raccolta di formule (livello, livello di potenza e livello di tensione):  
$ p = 10 \cdot \log_{10}\left(\frac{P}{\qty{1}{\watt}}\right)\unit{\dBW}$ 
e risolviamo per $P$:
$P = \qty{1}{\watt}\cdot 10^{\frac{p}{\qty{10}{\dBW}}}$
Con $p_\text{Ausgang}$ dal testo del problema si ottiene la potenza d’uscita:
$P = \qty{1}{\watt}\cdot 10^{\frac{p_\text{Ausgang}}{\qty{10}{\dBW}}}= \qty{1}{\watt}\cdot 10^{\frac{\qty{20}{\dBW}}{\qty{10}{\dBW}}}= \qty{1}{\watt}\cdot 10^{2} = \qty{10^2}{\watt}$

# Scorciatoia
Chi ha lavorato un po’ con i logaritmi e la tabella degli ausili sa che $\qty{20}{\dB} \rightarrow 100$ corrisponde e quindi $\qty{20}{\dBW} \rightarrow \qty{100}{\watt} = \qty{10^2}{\watt} $ corrisponde.
