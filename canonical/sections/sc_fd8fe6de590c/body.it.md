[index:Strahlungsleistung]

Nella sezione [sec:effektive_strahlungsleistung_erp_1] abbiamo già conosciuto la *potenza irradiata effettiva* (ERP). A differenza della EIRP, essa non si riferisce a un radiatore isotropo, ma a un dipolo a semionda. Per il calcolo è determinante solo la potenza che effettivamente arriva al punto di alimentazione dell'antenna. Le perdite nella linea di alimentazione, ad esempio dovute all'attenuazione del cavo, devono quindi essere sottratte dalla potenza di uscita del trasmettitore.

La potenza irradiata effettiva risulta dalla potenza fornita all'antenna e dal guadagno d'antenna nella direzione considerata:

$P_\mathrm{ERP}=P_\mathrm{Ant}\cdot G_\mathrm{d}$

Dove $G_\mathrm{d}$ è il guadagno d'antenna riferito a un dipolo a semionda come fattore lineare.

[question:AG501]

<indepth>
Potenza irradiata effettiva o equivalente?

L'abbreviazione ERP sta per Effective Radiated Power (potenza irradiata effettiva). Nella letteratura specialistica si trova però anche la denominazione Equivalent Radiated Power (potenza irradiata equivalente).

È interessante notare che anche l'Unione Internazionale delle Telecomunicazioni (ITU) utilizza entrambe le denominazioni: mentre nel regolamento delle radiocomunicazioni (RR, numero 1.162) si parla di Effective Radiated Power, in varie raccomandazioni ITU (ad es. ITU-T K.70 e K.91) viene utilizzata la denominazione Equivalent Radiated Power.

Anche le autorità nazionali delle telecomunicazioni, ad esempio in Germania, Canada e Australia, utilizzano la denominazione Equivalent Radiated Power.

Entrambi i termini designano la stessa grandezza fisica, cioè la potenza irradiata riferita a un dipolo a semionda. Sono quindi da considerarsi sinonimi.

Per uniformità, nei testi didattici di 50ohm utilizziamo costantemente la denominazione

- «potenza irradiata effettiva» per ERP e

- «potenza isotropica equivalente irradiata» per EIRP.
  
</indepth>

La potenza al punto di alimentazione dell'antenna può essere determinata dalla potenza di uscita del trasmettitore e dall'attenuazione della linea di alimentazione. A questo scopo, l'attenuazione viene convertita in un fattore di attenuazione lineare $D$. Con un'attenuazione di ad esempio $\qty{10}{\dB}$, questo fattore è $\num{0,1}$, cosicché solo un decimo della potenza del trasmettitore arriva all'antenna:

$P_\mathrm{Ant}=D\cdot P_\mathrm{Sender}$

Solo questa potenza effettivamente fornita viene poi moltiplicata per il guadagno d'antenna per calcolare l'ERP.

[question:AK104]

Nella prossima domanda è essenziale prestare attenzione ai segni di calcolo. Le perdite vengono sottratte dalla potenza di trasmissione e poi moltiplicate per il fattore di guadagno ($G_\mathrm{Antenne}$).
Poiché si deve calcolare l'ERP, il riferimento deve essere a un dipolo a semionda.

[question:AG502]

Un suggerimento per la soluzione corretta della prossima domanda è già fornito dalla [tabella ausiliaria UFCOM delle bande di frequenza](https://www.bakom.admin.ch/dam/de/sd-web/NMOiPhk4y4w5/hilfstabellen_frequenzbaender.pdf) e dalla sezione [sec:antennengewinn]. Lì è prescritta come potenza massima per la banda dei $\qty{630}{\meter}$ una EIRP di $\qty{5}{\watt}$. Un dipolo a semionda per questa frequenza avrebbe una lunghezza di circa $\qty{315}{\meter}$ e quindi per la maggior parte dei radioamatori è difficilmente realizzabile. Nella pratica si utilizzano quindi spesso antenne fortemente accorciate, il cui rendimento è significativamente inferiore a quello di un dipolo a semionda non accorciato. Un guadagno d'antenna di $\qty{-20}{\dBd}$ è quindi del tutto plausibile. Poiché il cavo coassiale utilizzato ha solo una breve lunghezza, la sua attenuazione in questa banda di frequenza può essere trascurata. Prova ora a risolvere la seguente domanda.

[question:AG503]
