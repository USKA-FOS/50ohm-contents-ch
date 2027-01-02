In ogni apparecchio radio sono presenti una o più stabilizzazioni di tensione, poiché la tensione d’ingresso, specialmente nei dispositivi alimentati a batteria, può fluttuare e farebbe cambiare frequenza a moduli sensibili, come ad esempio gli oscillatori.

Le stabilizzazioni di tensione esistono in 3 varianti:
1. *Circuito con diodo Zener*
2. *Regolatori di tensione lineari*
3. *Regolatori di tensione fissi* in un circuito integrato

Il *circuito con diodo Zener* (cfr. figura [ref:a_stab_z_diode]) rappresenta un circuito molto semplice per stabilizzare la tensione d’uscita, poiché il diodo Zener può mantenere la tensione d’uscita stabile entro certi limiti.

Il diodo Zener viene sempre utilizzato con una resistenza in serie e in polarizzazione inversa ($-U_Z$). I diodi Zener con tensioni di breakdown $U_Z$ da $\qty{5}{\volt}$ mostrano un andamento molto ripido della caratteristica (cfr. figura [ref:a_z_diode_kennlinie]) e sono quindi molto adatti per la stabilizzazione di tensione. Il rendimento del circuito è molto basso, poiché si devono considerare le perdite nella resistenza in serie $R_V$ e nel diodo Zener.

<margin>
[picture:323:a_stab_z_diode:Stabilizzazione di tensione con diodo Zener]
[picture:862:a_z_diode_kennlinie:Caratteristica di un diodo Zener]
</margin>

La soluzione del seguente esercizio è un po' più elaborata. Prima si determina la potenza d’uscita dalla resistenza di carico e dalla corrente di carico. Successivamente si calcola la potenza d’ingresso assorbita dalla tensione di alimentazione e dalla somma della corrente di carico e della corrente del diodo Zener. Il rendimento risulta quindi dal rapporto tra potenza erogata e potenza assorbita.

[question:AD321]

---

I *regolatori di tensione lineari* stabilizzano la tensione d’uscita facendo funzionare un transistor di potenza come resistenza variabile e formando, insieme alla resistenza di carico, un partitore di tensione.

<margin>
[picture:1079:a_diskrete_pannungsstabilisierung:stabilizzazione di tensione realizzata in modo discreto]
</margin>

Nella domanda seguente è rappresentata una stabilizzazione di tensione discreta con transistor di serie. Attraverso un diodo Zener viene generata una tensione di riferimento di $\qty{5,6}{\volt}$ alla base del transistor. Il potenziale dell'emettitore, in condizioni operative di un transistor al silicio, è di circa $\qty{0,6}{\volt}$ inferiore al potenziale di base. La tensione d’uscita regolata si attesta quindi a circa $\qty{5}{\volt}$.

La corrente di carico scorre anche attraverso il transistor, e per questo motivo esso si riscalda molto con correnti di carico elevate. I cosiddetti transistor di serie si trovano quindi sempre su un dissipatore di calore nelle stabilizzazioni di tensione regolate linearmente.

<margin>
[photo:246:a_Längstransistor 2N3055 auf Kühlkörper:Il transistor di serie in un alimentatore regolato linearmente deve sopportare grandi potenze dissipate e viene quindi montato su un dissipatore di calore.]
</margin>

[question:AD315]

La potenza dissipata $P_V$ risulta dalla differenza tra $P_{\mathrm{in}}$ e $P_{\mathrm{out}}$. Insieme alla formula della potenza $P = U \cdot I$ si può calcolare la potenza dissipata.

[question:AD319]

Nei regolatori di tensione lineari, il rendimento è spesso molto basso per motivi intrinseci al sistema. A tal proposito c'è una domanda sul rendimento, che può essere risolta con la formula nota di sopra $\eta = \frac{P_{\mathrm{out}}}{P_{\mathrm{in}}}$.

[question:AD320]

---

Oltre al diodo Zener e al regolatore lineare, esistono anche *regolatori di tensione fissi* in un circuito integrato. I regolatori di tensione fissi funzionano come i regolatori lineari con transistor di serie e includono un riferimento di tensione molto preciso insieme a una regolazione elettronica ottimale. Anche se la tensione d’ingresso fluttua fortemente (ad esempio $\qty{\pm 2}{\volt}$), sul lato del carico la variazione di tensione è misurabile solo nell'ordine dei millivolt. I condensatori su entrambi i lati del regolatore di tensione fisso devono essere scelti secondo le specifiche del produttore, altrimenti possono verificarsi oscillazioni indesiderate nel comportamento di regolazione del circuito.

<margin>
[picture:200:a_Festspannungsregler:Regolatore di tensione fisso]
</margin>

---

Un regolatore di tensione fisso mantiene la sua tensione d’uscita ampiamente costante, purché la tensione d’ingresso sia sufficientemente superiore alla tensione d’uscita. La tensione d’uscita rimane quindi pressoché invariata, anche se la tensione d’ingresso fluttua.

[question:AD316]
[question:AD317]

<tip>
Affinché il circuito di regolazione interno funzioni in modo ottimale, la tensione d’ingresso nei regolatori di tensione fissi standard (ad esempio tipo 7812 per una tensione fissa di $\qty{12}{\volt}$) deve essere di circa $\qty{3}{\volt}$ maggiore della tensione d’uscita, quindi almeno $\qty{15}{\volt}$. Esistono regolatori di tensione fissi per i quali la tensione d’ingresso deve essere solo di $\qty{1}{\volt}$ maggiore della tensione d’uscita. Questi regolatori si chiamano regolatori di tensione a bassa caduta (Low-Drop).
</tip>

---

Per risolvere il seguente esercizio utilizziamo nuovamente la relazione nota: la potenza dissipata $P_V$ del regolatore di tensione fisso risulta dalla differenza tra $P_{\mathrm{in}}$ e $P_{\mathrm{out}}$.

[question:AD318]

<tip>
Il procedimento di soluzione inizia con il calcolo della corrente di carico: $I_L$. Nota: la corrente nel conduttore di massa del regolatore di tensione fisso è trascurabilmente piccola e quindi non viene considerata.
</tip>

<margin>
[photo:245:a_Festspannungsregler:Regolatori di tensione fissi per $\qty{5}{\volt}$, $\qty{12}{\volt}$ e $\qty{9}{\volt}$ su dissipatore di calore]
</margin>