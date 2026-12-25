Se un impianto radioamatoriale fisso trasmette con una potenza irradiata effettiva superiore a $\qty{6}{\watt}$ ERP, il radioamatore deve dimostrare con un calcolo che sono rispettati i valori limite di immissione dell'ORNI (calcolo delle immissioni di radiazioni non ionizzanti o *dichiarazione di emissione*). Il valore determinante è $\qty{6}{\watt}$ ERP – non $\qty{6}{\watt}$ di potenza di trasmissione!

% Regolamentazione tedesca rimossa: Notifica alla BNetzA secondo § 9 BEMFV a partire da 10 W EIRP ("autodichiarazione")

Anche senza un calcolo preciso, diventa rapidamente evidente che la combinazione di $\qty{6}{\watt}$ di potenza di trasmissione e un guadagno d'antenna di $\qty{13}{\dBd}$ (fattore $\num{20}$) nella domanda seguente supera chiaramente il valore limite di $\qty{6}{\watt}$ ERP.

<indepth>
Per esercitarsi si può comunque fare il calcolo: utilizziamo nuovamente la formula dalla raccolta di formule:

$P_\mathrm{ERP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a}{\qty{10}{\dB}}} = \qty{6}{\watt} \cdot 10^{\frac{\qty{13}{\dBd}}{\qty{10}{\dB}}} \approx \qty{120}{\watt}$

Anche questo calcolo può essere facilmente eseguito a mente, scomponendo il guadagno in singole parti significative:
  
$\qty{13}{\dBd} = \qty{10}{\dB} + \qty{3}{\dB}$

Si ottiene quindi:

$P_\mathrm{ERP} = \qty{6}{\watt} \cdot 10 \cdot 2 = \qty{120}{\watt}$
</indepth>

[question:EK104]

<law>
Il testo completo della legge si trova nell'[Ordinanza sulla protezione dalle radiazioni non ionizzanti, Art. 13](https://www.fedlex.admin.ch/eli/cc/2000/38/de#art_13)
</law>
  
Nella [Guida alla dichiarazione di emissione per impianti radioamatoriali](https://uska.ch/de/download/wegleitung-d-08-03-02-rev-a-1/) dell'USKA è descritto come determinare la distanza di sicurezza. I valori limite di immissione devono essere rispettati ovunque le persone possano trovarsi (ORNI Art. 13).

<margin>
L'*USKA* supporta i propri membri nella dichiarazione di emissione per la propria stazione radioamatoriale.

[Diventa ora membro dell'USKA!](https://uska.ch/de/uska-beitreten/)
</margin>

% Fonte tedesca rimossa: [Istruzioni per l'esecuzione della notifica di impianti radioamatoriali fissi secondo §9 della BEMFV](https://50ohm.de/abemfv)

È importante notare: la distanza di sicurezza non si riferisce a un singolo punto dell'antenna, ma all'intera struttura dell'antenna. In altre parole, per ogni punto dell'antenna deve essere garantito che al di fuori della distanza di sicurezza calcolata i valori limite siano rispettati.

[question:EK107]
