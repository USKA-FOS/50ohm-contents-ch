I valori limite di immissione dell'ORNI si applicano ad ogni impianto radioamatoriale fisso, indipendentemente dalla potenza. Il radioamatore ne dimostra il rispetto tramite calcolo (calcolo delle immissioni di radiazioni non ionizzanti o *dichiarazione di emissione*), ad esempio per una domanda di costruzione. Per il calcolo è determinante la potenza irradiata efficace (ERP), non la sola potenza di trasmissione.

% Regolamentazione tedesca rimossa: Notifica al BNetzA secondo § 9 BEMFV da 10 W EIRP ("autodichiarazione")

Anche senza un calcolo preciso, diventa rapidamente evidente che la combinazione di $\qty{6}{\watt}$ di potenza di trasmissione e un guadagno d'antenna di $\qty{13}{\dBd}$ (fattore $\num{20}$) nella domanda seguente produce un'elevata potenza irradiata.

<indepth>
Per esercizio si può comunque calcolare: utilizziamo nuovamente la formula dalla raccolta di formule:

$P_\mathrm{ERP} = P_\mathrm{Sender} \cdot 10^{\frac{g_d-a}{\qty{10}{\dB}}} = \qty{6}{\watt} \cdot 10^{\frac{\qty{13}{\dBd}}{\qty{10}{\dB}}} \approx \qty{120}{\watt}$

Anche questo calcolo può essere facilmente eseguito a mente, scomponendo il guadagno in singole parti significative:

$\qty{13}{\dBd} = \qty{10}{\dB} + \qty{3}{\dB}$

Risulta quindi:

$P_\mathrm{ERP} = \qty{6}{\watt} \cdot 10 \cdot 2 = \qty{120}{\watt}$
</indepth>

[question:EK104]

<law>
Il testo completo della legge si trova nell'[Ordinanza sulla protezione dalle radiazioni non ionizzanti, art. 13](https://www.fedlex.admin.ch/eli/cc/2000/38/de#art_13)
</law>

Nella [Guida alla dichiarazione di emissione per impianti radioamatoriali](https://uska.ch/de/download/wegleitung-d-08-03-02-rev-a-1/) dell'USKA è descritto come determinare la distanza di sicurezza. I valori limite di immissione devono essere rispettati ovunque le persone possano sostare (ORNI art. 13).

<margin>
[Diventa ora membro dell'USKA!](https://uska.ch/de/uska-beitreten/)

L'*USKA* supporta i propri membri nella dichiarazione di emissione per la propria stazione radioamatoriale.
</margin>

% Fonte tedesca rimossa: [Guida all'esecuzione della notifica per impianti radioamatoriali fissi secondo §9 della BEMFV](https://50ohm.de/abemfv)

Importante: la distanza di sicurezza non si riferisce a un singolo punto dell'antenna, ma all'intera struttura dell'antenna. In altre parole, per ogni punto dell'antenna deve essere garantito che al di fuori della distanza di sicurezza calcolata i valori limite siano rispettati.

[question:EK107]
