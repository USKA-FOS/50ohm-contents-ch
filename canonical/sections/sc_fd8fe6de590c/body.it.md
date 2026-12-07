[index:Strahlungsleistung]

Nella sezione [sec:effektive_strahlungsleistung_erp_1] abbiamo già conosciuto la *potenza irradiata effettiva* (ERP). A differenza dell'EIRP, essa non si riferisce a un radiatore isotropico, ma a un dipolo a semionda. Per il calcolo è rilevante solo la potenza che effettivamente arriva al punto di alimentazione dell'antenna. Le perdite nella linea di alimentazione, ad esempio dovute all'attenuazione del cavo, devono quindi essere sottratte dalla potenza di uscita del trasmettitore.

La potenza irradiata effettiva risulta dalla potenza fornita all'antenna e dal guadagno d'antenna nella direzione considerata:

$P_\mathrm{ERP}=P_\mathrm{Ant}\cdot G_\mathrm{d}$

Dove $G_\mathrm{d}$ è il guadagno d'antenna riferito a un dipolo a semionda come fattore lineare.

[question:AG501]

La potenza al punto di alimentazione dell'antenna può essere determinata dalla potenza di uscita del trasmettitore e dall'attenuazione della linea di alimentazione. A tal fine, l'attenuazione viene convertita in un fattore di attenuazione lineare $D$. Con un'attenuazione di, ad esempio, $\qty{10}{\dB}$, questo fattore è $\num{0,1}$, cosicché solo un decimo della potenza del trasmettitore arriva all'antenna:

$P_\mathrm{Ant}=D\cdot P_\mathrm{Sender}$

Solo questa potenza effettivamente fornita viene poi moltiplicata per il guadagno d'antenna per calcolare l'ERP.

[question:AK104]

Nella prossima domanda è fondamentale prestare attenzione ai segni di calcolo. Le perdite vengono sottratte dalla potenza di trasmissione, che viene poi moltiplicata per il fattore di guadagno ($G_\mathrm{Antenne}$).
Poiché si deve calcolare l'ERP, il riferimento deve essere a un dipolo a semionda.

[question:AG502]

Un suggerimento per la soluzione corretta della prossima domanda è già fornito dalla [tabella ausiliaria UFCOM delle bande di frequenza](https://www.bakom.admin.ch/dam/de/sd-web/NMOiPhk4y4w5/hilfstabellen_frequenzbaender.pdf) e dalla sezione [sec:antennengewinn]. Lì, per la banda dei $\qty{630}{\meter}$ è prescritta una potenza massima di $\qty{5}{\watt}$ EIRP. Un dipolo a semionda per questa frequenza avrebbe una lunghezza di circa $\qty{315}{\meter}$ ed è quindi difficilmente realizzabile per la maggior parte dei radioamatori. Nella pratica si utilizzano quindi spesso antenne fortemente accorciate, il cui rendimento è significativamente inferiore a quello di un dipolo a semionda non accorciato. Un guadagno d'antenna di $\qty{-20}{\dBd}$ è quindi del tutto plausibile. Poiché il cavo coassiale utilizzato ha solo una breve lunghezza, la sua attenuazione in questa banda di frequenza può essere trascurata. Prova ora a risolvere la seguente domanda.

[question:AG503]
