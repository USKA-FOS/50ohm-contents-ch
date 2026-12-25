
[index:Oberwellen] [index:Harmonische] [index:Nebenaussendungen]

Nelle sezioni [sec:unerwuenschte_aussendungen_1] e [sec:unerwuenschte_aussendungen_2] abbiamo già conosciuto le emissioni indesiderate sotto forma di *armoniche superiori* e *emissioni spurie*. Le armoniche superiori, o semplicemente armoniche, di un segnale si formano sempre quando si verificano deviazioni dalla curva sinusoidale ideale e sono sempre multipli interi della frequenza fondamentale, come mostrato nella figura [ref:a_harmonische].

Un esempio è dato dalla seguente domanda d'esame: Se un amplificatore viene sovramodulato, le cime dell'ampiezza del segnale sinusoidale vengono limitate – ciò genera armoniche superiori.

[question:AJ207]

<margin>
[picture:868:a_harmonische: Armoniche superiori (OW), armoniche (Harm.) ed emissioni spurie (NA)]
</margin>

---

Quando si considerano i multipli della frequenza fondamentale di un segnale, distinguiamo tra i termini *armonica e armonica superiore* del segnale. Questi due termini differiscono solo nella loro definizione e nel modo di contarli. La 1ª armonica di un segnale è la sua frequenza fondamentale stessa. La 2ª armonica corrisponde alla 1ª armonica superiore di un segnale, la 3ª armonica alla 2ª armonica superiore di un segnale e così via. La tabella accanto [ref:a_harmonische_tabelle] mostra la relazione.

<margin>
| l: Multiplo della frequenza fondamentale | l: Armonica | l: Armonica superiore |
| $f_0$ | 1 | – |
| $2 \cdot f_0$ | 2 | 1 |
| $3 \cdot f_0$ | 3 | 2 |
| $4 \cdot f_0$ | 4 | 3 |
[table:a_harmonische_tabelle:Armoniche e armoniche superiori]
</margin>

---
  
[question:AJ203]
[question:AJ204]

<tip>
La radio FM è la classica radio analogica in onda ultracorta (FM). La trasmissione dei programmi radiofonici avviene nella banda di frequenza da 87,5 a 108 MHz.

In Svizzera, la diffusione FM avrebbe dovuto essere interrotta entro la fine del 2026; la SRG ha già spento i suoi trasmettitori FM alla fine del 2024. Tuttavia, nel dicembre 2025, il Parlamento ha deciso di continuare a consentire la diffusione FM. L'UFCOM assegnerà nuove concessioni radio FM per gli anni dal 2027 al 2034.
</tip>

Se si desidera sopprimere singolarmente determinate armoniche superiori o armoniche di un segnale, ciò può essere ottenuto, oltre che con il classico filtro per armoniche (filtro passa-basso), anche mediante i cosiddetti *circuiti trappola*. Un circuito trappola sopprime al massimo esattamente una frequenza e lascia passare quasi indisturbate tutte le altre.

[question:AJ210]

---

L'UFCOM fa riferimento alle **Radio Interface Regulations** **RIR** per i dati tecnici da rispettare. La RIR1101 contiene i requisiti per gli impianti radioamatoriali. La Svizzera si basa strettamente sul Regolamento delle radiocomunicazioni dell'ITU (Allegato 3) e sulle norme europee armonizzate (ETSI EN 301 783).
L'attenuazione delle emissioni spurie (*Spurious Emissions*) rispetto alla potenza della frequenza principale deve rispettare i seguenti valori minimi.

| **Frequenze**   | **Valore limite per le emissioni spurie**                     |
| **Fino a 30 MHz**   | Valore più alto tra −(43 + 10 · log₁₀(PEP)) dBc e −50 dBc |
| **Oltre 30 MHz**  | Valore più alto tra −(43 + 10 · log₁₀(PEP)) dBc e −70 dBc |

La figura [ref:a_uagw3] mostra i valori limite ammissibili per due diverse potenze di trasmissione.

<margin>
[picture:1139:a_uagw3:Atenuazione delle armoniche superiori secondo ETSI EN 301 783 per diverse frequenze e potenze]
</margin>

<indepth>
Il successo delle moderne telecomunicazioni si basa anche su norme internazionali ben disponibili. Importanti organizzazioni di normazione sono:

- **I**nternational **T**elecommunication **U**nion (**ITU**)

- **C**onférence **E**uropéenne des Administrations des **P**ostes et des **T**élécommunications (**CEPT**)

- **E**uropean **T**elecommunications **S**tandards **I**nstitute (**ETSI**)

</indepth>

<margin>
**Esempio numerico per le onde corte**

Consideriamo un trasmettitore in onde corte con una potenza di picco in modulazione (PEP) di **100 W**.
Secondo la formula ETSI citata prima, si ottiene:

$43 + 10 \cdot \log_{10}(100) = 43 + 20 = \qty{63}{\dB}$

Il valore limite è il meno severo dei due valori −63 dBc e −50 dBc, quindi **−50 dBc**.
Ciò significa: l'emissione spuria deve essere almeno 50 dB al di sotto della potenza di riferimento.

Convertito in una potenza assoluta:

$P_{\text{spuria}} = \qty{100}{\watt} \cdot 10^{-50/10} = \qty{1}{\milli\watt}$

**Risultato pratico:**
Per un trasmettitore con 100 W PEP, il valore limite per le emissioni spurie è **$\qty{1}{\milli\watt}$**.

**Esercizio di calcolo**

Calcola il livello massimo consentito per le emissioni spurie di un trasmettitore QRP in onde corte con $\qty{1}{\watt}$ PEP!
Il risultato corretto è: $\qty{50}{\micro\watt}$  (-43 dBc)
</margin>

Le emissioni indesiderate devono essere limitate al minimo possibile e non devono in alcun caso superare il valore limite per le emissioni spurie. Questi limiti si applicano sia ai produttori di apparecchi radioamatoriali commerciali che agli apparecchi radio autocostruiti.

Per la banda delle onde corte sotto $\qty{30}{\mega\hertz}$, le emissioni spurie e le armoniche superiori devono essere attenuate di almeno $\qty{50}{\dB}$ rispetto al livello di picco massimo del segnale di trasmissione del trasmettitore (PEP), purché la potenza dei segnali sia al di sopra di un livello di $\qty{50}{\micro\watt}$ (cfr. figura [ref:a_uagw1]).

[question:AJ224]

<margin>
[picture:1140:a_uagw1:Atenuazione delle armoniche superiori banda OC]
</margin>

<margin>
[picture:918:a_uagw:Atenuazione delle armoniche superiori banda VHF/UHF/SHF]
</margin>

Per la banda VHF/UHF/SHF sopra $\qty{30}{\mega\hertz}$, le emissioni spurie e le armoniche superiori devono essere attenuate di almeno $\qty{70}{\dB}$ rispetto al livello di picco massimo del segnale di trasmissione del trasmettitore (PEP), purché la potenza dei segnali sia al di sopra di un livello di $\qty{50}{\micro\watt}$ (cfr. figura [ref:a_uagw]).

[question:AJ225]

%DARC TODO BILD VON DL1COM EINBAUEN
Con un analizzatore di spettro è possibile effettuare una misurazione delle armoniche superiori o armoniche (in inglese harmonics) in modalità *Spurious Emissions*, come mostrato nelle figure [ref:a_uagw1] e [ref:a_uagw]. L'analizzatore di spettro rileva automaticamente il livello della portante e la soppressione delle armoniche e li visualizza inoltre sullo schermo. Quando si costruisce un apparecchio autonomamente, è cruciale assicurarsi attraverso misurazioni che i valori limite prescritti siano rispettati. Un produttore commerciale di apparecchi radio conferma il rispetto di questi limiti con la dichiarazione di conformità CE, tuttavia può accadere che singoli apparecchi non soddisfino i requisiti – in tali casi l'UFCOM può vietarne il funzionamento, l'importazione e la vendita.

Le emissioni indesiderate non si formano solo a causa delle armoniche superiori, ma possono anche verificarsi nell'elaborazione di frequenza dei trasmettitori – ad esempio attraverso prodotti di miscelazione indesiderati, fluttuazioni nella tensione di alimentazione o una sovramodulazione del segnale BF. Questo lo esamineremo più in dettaglio di seguito.

Per sopprimere i prodotti di miscelazione indesiderati – ma anche le armoniche superiori – dopo i miscelatori viene spesso utilizzato un filtro passa-banda. Soprattutto nei trasmettitori a banda singola e negli apparecchi per le bande VHF, UHF e SHF, vengono impiegati filtri passa-banda invece dei classici filtri passa-basso per armoniche. In questi apparecchi radio spesso devono essere soppressi anche componenti del segnale che si formano già durante l'elaborazione del segnale di trasmissione e possono addirittura trovarsi al di sotto della frequenza di trasmissione effettiva.

[question:AJ211]
[question:AJ209]
[question:AJ208]

Le emissioni indesiderate possono anche essere presenti nelle immediate vicinanze del segnale di trasmissione. Queste sono difficili o impossibili da sopprimere con l'uso di filtri e dovrebbero quindi essere efficacemente soppresse già all'inizio dell'elaborazione del segnale attraverso misure appropriate. Spesso tali *emissioni spurie*, o anche dette *prodotti secondari* (comunemente chiamati «splatter»), che allargano involontariamente il segnale di trasmissione, sono causate da un'impostazione troppo alta dell'amplificatore del microfono di un trasmettitore. Ciò distorce il segnale BF, con conseguenti emissioni spurie indesiderate. La figura [ref:a_harmonische] mostra le emissioni spurie.

[question:AJ219]

Anche una tensione di alimentazione non sufficientemente stabilizzata degli stadi finali del trasmettitore può generare emissioni indesiderate. Ad esempio, un alimentatore mal filtrato o stabilizzato (con tensione di ronzio) sul lato della tensione di alimentazione può portare a emissioni AM dello stadio finale. Anche le interferenze di segnali BF sul lato dell'alimentazione di rete di un trasmettitore possono causare corrispondenti emissioni AM. Ciò è spesso percepibile nelle emissioni CW come portante/tono «ronzante», specialmente nei trasmettitori più vecchi.

[question:AJ222]
[question:AJ223]
