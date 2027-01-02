# Dati
Potenza d’uscita del trasmettitore: $p_\text{Sender, Ausgang} = \qty{1}{\watt}$  
Guadagno: $g_\text{Endstufe} = \qty{10}{\dezibel}$  

# Procedimento di soluzione
Utilizziamo la formula $\unit{\dBm}$ dalla raccolta di formule (livello, livello di potenza e livello di tensione):  
$ p = 10 \cdot \log_{10}\left(\frac{P}{\qty{1}{\milli\watt}}\right)\unit{\dBm}$ 
e calcoliamo così il livello d’ingresso nello stadio finale:
$ p_\text{Endstufe, Eingang} = 10 \cdot \log_{10}\left(\frac{p_\text{Sender, Ausgang}}{\qty{1}{\milli\watt}}\right)\unit{\dBm}= 10 \cdot \log_{10}\left(\frac{\qty{1}{\watt}}{\qty{10^{-3}}{\watt}}\right)\unit{\dBm} \\ = 10 \cdot \log_{10}\left(10^{3}\right)\unit{\dBm}= 10 \cdot \qty{3}{\dBm}\\ = \qty{30}{\dBm}$ 
Il livello d’uscita risulta quindi dalla semplice addizione:
$ p_\text{Ausgang} = p_\text{Eingang} + g_\text{Verstärkung} = \qty{30}{\dBm} + \qty{10}{\dB} = \qty{40}{\dBm}$

# Abbreviazione
Chi ha un po’ di pratica con i logaritmi e la tabella degli ausili può calcolare la soluzione a mente.  
$\qty{1}{\watt}$ corrisponde a $\qty{1000}{\milli\watt}$, ossia a $\qty{30}{\dBm}$; aggiungendo il guadagno di $\qty{10}{\dezibel}$ si ottiene $\qty{40}{\dBm}$.