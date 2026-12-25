<margin>
[picture:804:mischer_linear_vs_nichtlinear:Resistenza lineare e diodo non lineare]
</margin>

I componenti e i moduli possono comportarsi in modo *lineare* o *non lineare*. In un componente lineare, la grandezza di uscita è proporzionale alla grandezza di ingresso. Ad esempio, una resistenza ideale ha una caratteristica lineare. Al contrario, la caratteristica di un diodo è non lineare (cfr. figura [ref:mischer_linear_vs_nichtlinear]).

Per un processo di miscelazione, un comportamento puramente lineare non è sufficiente. Se più segnali vengono trasmessi attraverso un circuito lineare, possono essere amplificati, attenuati o sommati tra loro, ma non si influenzano reciprocamente. In questo modo non si generano nuove componenti di frequenza.

Affinché avvenga una miscelazione, i segnali di ingresso devono essere combinati tra loro. Ciò può avvenire, ad esempio, attraverso la caratteristica non lineare di un diodo o di un transistor. Un'altra possibilità frequentemente utilizzata consiste nel commutare rapidamente o invertire la polarità del segnale di ingresso utilizzando il segnale dell'oscillatore locale. Anche un tale processo di commutazione non è un'operazione lineare e fa sì che i due segnali vengano combinati.

È proprio questa proprietà che viene sfruttata intenzionalmente in un mixer. Pertanto, gli stadi di miscelazione funzionano con componenti non lineari o con circuiti in cui transistor o diodi vengono commutati dal segnale dell'oscillatore locale.
Nella pratica, tuttavia, si formano anche molti prodotti di miscelazione indesiderati di ordine superiore, che devono essere soppressi intenzionalmente attraverso misure tecniche come la filtrazione.

[question:AF212]

L'obiettivo di un mixer è che alla sua uscita appaiano idealmente solo i prodotti di miscelazione desiderati e che i prodotti di miscelazione indesiderati e i segnali di ingresso siano soppressi al massimo.

Questo obiettivo si raggiunge meglio con l'aiuto di un cosiddetto miscelatore bilanciato. Questo è costruito con 4 diodi o transistor in configurazione ad anello (cfr. applet nell'approfondimento). Grazie alla sua struttura simmetrica, i segnali di ingresso sono soppressi al massimo in uscita. Altre configurazioni di mixer, come il mixer a doppio diodo, il mixer a doppio transistor e il mixer a diodi additivo, a causa della loro struttura asimmetrica, lasciano sempre passare anche uno dei segnali di ingresso verso l'uscita.

<indepth>
Funzionamento di un mixer ad anello:

L'oscillatore locale ($U_2$ nello schema) commuta sempre due diodi opposte durante una mezza onda in conduzione, mentre le altre due diodi sono interdette. Nella mezza onda successiva dell'oscillatore locale, le condizioni si invertono esattamente. Per questo, l'ampiezza dell'oscillatore locale ($U_2$) deve essere sufficientemente alta, in modo che le diodi possano essere sufficientemente pilotate durante le semionde positive e negative.

In questo modo, l'anello di diodi funziona come un invertitore di polarità per il segnale applicato all'ingresso ($U_1$).
Per ottenere un buon risultato di miscelazione riguardo ai prodotti di miscelazione indesiderati e alla soppressione del segnale di ingresso, la sua ampiezza deve essere significativamente inferiore all'ampiezza dell'oscillatore locale.
Valori ottimali vengono raggiunti dai cosiddetti mixer ad anello ad alto livello, il cui livello LO è di $\qty{10}{\milli\watt}$ e oltre.

<webonly>
[include:applet_ringmodulator]
</webonly>
<latexonly>
[picture:805:mischer_ringmischer:Miscelatore bilanciato, mixer ad anello o anche modulatore ad anello]
</latexonly>
</indepth>

<tip>
È importante notare che il mixer ad anello può essere distinto dal circuito di un raddrizzatore a diodi, che appare molto simile, dal fatto che nel mixer ad anello le diodi sono collegate in serie a formare un anello (il catodo di ciascuna è collegato all'anodo della successiva). Nel raddrizzatore, invece, sono sempre collegati 2 catodi e 2 anodi.
</tip>

Il miscelatore bilanciato, chiamato anche mixer ad anello o modulatore ad anello, è il più adatto per sopprimere i segnali di uscita indesiderati.

[question:AF213]
[question:AF214]
