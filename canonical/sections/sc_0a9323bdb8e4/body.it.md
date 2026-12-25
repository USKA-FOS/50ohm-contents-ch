test Questa pagina viene temporaneamente utilizzata dai redattori come sandbox quando è necessario simulare qualcosa (ad esempio quando qualcosa non funziona) e serve anche come «contenitore di modelli» per poter recuperare tramite copia e incolla nel Markdown elementi ricorrenti (come ad esempio le caselle colorate nella colonna di destra).
Il contenuto originale è ancora qui dentro, perché finora non è chiaro se sarà ancora necessario.

**Se sei un partecipante al corso, salta queste informazioni interne e scorri verso il basso fino al punto «DA QUI TESTO ORIGINALE».**


**Modelli**

<margin>
L'*USKA*, in quanto associazione degli radioamatori svizzeri, è organizzata nell'International Amateur Radio Union (IARU) e rappresenta lì gli interessi dei suoi membri nella comunità mondiale dei radioamatori.

[Diventa ora membro dell'USKA!](https://uska.ch/de/uska-beitreten/)

</margin>


<margin>
qui sono tutti i diversi riquadri come modello
</margin>

<indepth>
Questo è un testo di esempio con il comando (indepth). Genera il riquadro grigio «Approfondimento».
</indepth>

<tip>
Questo è un testo di esempio con il comando (tip). Genera il riquadro rosso «Suggerimento».
</tip>

<attention>
Questo è un testo di esempio con il comando (attention). Genera il riquadro giallo «Attenzione».
</attention>

<danger>
Questo è un testo di esempio con il comando (danger). Questo genera il riquadro rosso «Pericolo».
</danger>

<unit>
Questo è un testo di esempio con il comando (unit). Questo genera il riquadro verde «Nuova unità».
</unit>

<law>
Questo è un testo di esempio con il comando (law). Questo genera il riquadro blu «Base giuridica».
Viene utilizzato per spiegazioni o collegamenti a leggi, ordinanze, RR, CEPT, scheda informativa UFCOM, ecc.
[testo visualizzato](Direktlink zur Zielseite)

[Scheda informativa UFCOM sulla radioamatoriale](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk)
</law>

<margin>
Ecco come devono essere strutturate le caselle Law.
- Le leggi vengono collegate con il nome completo (abbreviazione) Art., Abs., Bst. come link diretto all'articolo su FedLex.
- Collegamenti a eGov - collegare l'ultima pagina prima del login. Collegare il titolo. Non collegare «eGov».
- Collegare i titoli dei capitoli della scheda informativa UFCOM a https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk (ci sono altre posizioni per la scheda informativa sul sito web dell'UFCOM. Ma deve essere utilizzata questa qui).
- nelle caselle con più di una legge, riga vuota tra di esse
</margin>

<law>
Il testo completo della legge si trova nell'[ordinanza sull'utilizzazione dello spettro delle radiofrequenze (OUS) art. 42, cpv. 2, lett. b](https://www.fedlex.admin.ch/eli/cc/2020/1024/de#art_47)
</law>

<law>
Link diretto a eGov per l'[ordinazione di un nominativo](https://www.egov.swiss/de/amateurfunk/rufzeichen-privatpersonen-beschreibung)
</law>

<law>
Scheda informativa UFCOM sul radioamatoriale; capitolo 1.2: [Autorizzazione all’emissione per persone senza certificato di abilitazione](https://www.bakom.admin.ch/de/amateurfunk#Merkblatt-Amateurfunk)

  
Link diretto al sito web UFCOM [Ordinare un'autorizzazione all’emissione](https://www.bakom.admin.ch/de/amateurfunk#Gesuch-Sprecherlaubnis-f%C3%BCr-Funkamateurclubs) 
</law>


<margin>
Link esterno
Ecco come si crea un link diretto a una pagina esterna [testo visualizzato](Direktlink zur Zielseite)
</margin>



**Collegamento interno**

Questo è un test per un collegamento interno a un'altra sezione all'interno del sito web 50Ohm. - Così deve essere - 
Va utilizzato quando, ad esempio, nel testo si legge «Questo l'abbiamo già trattato nella sezione [sec:rufzeichen]».

Questo test è per il collegamento errato. - Va bene così. Il redattore/revisore deve già notarlo e correggerlo. - 
Se si scrive il nome della sezione in maiuscolo [sec:Rufzeichen] o con l'aggiunta NE_ [sec:NE_rufzeichen] o con l'estensione .md [sec:rufzeichen.md] o .html [sec:rufzeichen.html] o in qualsiasi altro modo errato.

Questo test è per il collegamento tra corsi. - 

Ad esempio, se si vuole scrivere «nella sezione [sec:kondensator_2] si approfondirà ulteriormente» (riferimento a una sezione HB9 nell'edizione HB3).

Ad esempio quando si vuole scrivere «come abbiamo già imparato nella sezione [sec:kondensator_2].» (Riferimento a una sezione HB3 nell'edizione HB9 Upgrade.)



**Virgolette**
Questo è un «Test» per l'uso delle virgolette. Queste virgolette sono state create con CTRL+2.
Questo è un tentativo di creare <<Guilements>> (Guilements). Questo con il doppio uso dei segni maggiore/minore sulla tastiera.



**Serie di test per formule**
Si tratta di test sul perché certe formule NON vengono visualizzate centrate in Serif ma allineate a sinistra in SansSerif.

*Test ARK*

Originale dalla pagina del problema https://50ohm.uska.ch/50ohm_review_de/NEA_spitze_effektiv_wert.html  (6.13)

$U_{eff} = \frac{\hat{U}}{\sqrt{2}}$ oppure $\hat{U} = U_{eff} \cdot \sqrt{2}$

$ \hat{U} = \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{325}{\volt}$

$ U_\text{SS} = 2 \cdot \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{651}{\volt}$


Test con la terza formula incorporata in una frase:

La tensione picco-picco è $U_\text{SS} = 2 \cdot \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{651}{\volt}$ per una tensione di rete sinusoidale.


Ancora un test:
Ogni formula su una riga propria

$U_\text{SS} = 2 \cdot 230 \cdot \sqrt{2} \approx 651$

$A = 2 \cdot 230 \cdot \sqrt{2} \approx 651$

$U_{eff} = \frac{\hat{U}}{\sqrt{2}}$

---

Test con formula modificata
$$ invece di $ con formula su riga separata (che in realtà sarebbe vero LaTeX secondo FRV). Inoltre con qquad come spaziatura e \text per la «o»

$$
U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}
\qquad \text{o} \qquad
\hat{U} = U_\text{eff} \cdot \sqrt{2}
$$

---

$$
\hat{U} = \qty{230}{\volt} \cdot \sqrt{2}
\approx \qty{325}{\volt}
$$

---

e proseguiamo

$$
U_\text{SS} = 2 \cdot \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{651}{\volt}
$$

$$ apparentemente non funziona, quindi nuovo tentativo YPA con $ e tutto su una riga.

Righe 108-112 in una riga autonoma con $$

$$ U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}\qquad \text{oppure} \qquad\hat{U} = U_\text{eff} \cdot \sqrt{2}$$

Righe 108-112 in una riga con $ ma senza riga vuota
$U_\text{eff} = \frac{\hat{U}}{\sqrt{2}}\qquad \text{oppure} \qquad\hat{U} = U_\text{eff} \cdot \sqrt{2}$

Simulazione per formule nel testo continuo:

Per tensioni sinusoidali, il valore di picco o di cresta è circa 1,4 volte il valore efficace (vedi figura [ref:e_wechselspannung_kenngroessen]). Il calcolo esatto porta a una formula semplice: $U_{eff} = \frac{\hat{U}}{\sqrt{2}}$ oppure $\hat{U} = U_{eff} \cdot \sqrt{2}$

Se una tensione alternata viene indicata solo con la lettera $U$ senza aggiunte, di solito si intende il valore efficace. L'esempio più noto è la nostra tensione di rete di $\qty{230}{\volt}$ – anche qui si tratta del valore efficace. La tensione di picco è significativamente più alta, precisamente: $ \hat{U} = \qty{230}{\volt} \cdot \sqrt{2} \approx \qty{325}{\volt}$.


---
<unit>
Le formule non devono essere visualizzate in sans-serif. È interessante però che questa qui, nonostante la formattazione errata con $$ invece di $, venga centrata. (anche se centrata non lo è davvero, è più un rientro di 1/3 piuttosto che di 1/2)
  
$$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$$
  
</unit>

<unit>
qui poi invece di $$ con $. Allora diventa serif, ma il rientro rimane a 1/3 
  
$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$
  
</unit>

<margin>
questo è il test per verificare se le formule nella colonna di destra che non sono in una casella vengono centrate correttamente (1/2)
in alto con 1 dollaro in basso con 2 dollari

Nota aggiuntiva: apparentemente non dipende dalla casella.
  
$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$

$$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$$

</margin>

Questo è il test per verificare se i collegamenti $$ vengono emessi correttamente

$$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$$

Questo è il test per verificare se i collegamenti $ vengono emessi correttamente

$\qty{1}{\hertz} = \frac{1}{\unit{\second}}$

Nuovo test dove qualcosa viene emesso sulla riga ($ \...) vs ($\...) una formula sopra

$ \qty{1}{\hertz} = \frac{1}{\unit{\second}}$---**Conoscenze acquisite:**1.Le formule devono stare **da sole**, cioè **singolarmente** su una riga.
Non devono esserci altri caratteri sulla stessa riga. Niente «e», «o», segni di punteggiatura, ecc.
Inoltre, prima e dopo la formula deve esserci una riga vuota.Ergo
Se due formule valgono e devono essere collegate ad esempio con «e», devono trovarsi su due righe separate con righe vuote tra di esse.
Se devono stare su una riga con la parola in mezzo, ciò deve essere risolto con $formula1 \quad \text{o} \quad formula2£ (per rendere visibile la scrittura, il dollaro è stato sostituito da £. Sostituire £ con dollaro, quindi la formula verrà visualizzata come formula.)

2. uno o 2 dollari
2 dollari sarebbe vero LaTeX per formule separate (con serif e centrate). Uno per formule in linea.
Due qui non funziona affatto.
$formula$ porta al risultato desiderato (con serif e centrato)

**Fine provvisoria delle osservazioni**



**Originale da 6.28/132**
questa è una formula che viene visualizzata su 3 righe ma viene compressa molto. È una formula di «trasposizione di formule»

$\begin{split} g &= 10 \cdot \log_{10}\left(\left(\frac{U_1}{U_2}\right)^2\right)\\ g &= 10 \cdot 2 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \\ g &= 20 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \end{split}$

Approccio per ottenere più spazio bianco tra le formule: risoluzione in 3 formule ma su una riga (mediante $ prima e dopo le sottoformule) - probabilmente non funzionerà

$g &= 10 \cdot \log_{10}\left(\left(\frac{U_1}{U_2}\right)^2\right)\\$ $g &= 10 \cdot 2 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \\$   g &= 20 \cdot \log_{10}\left(\frac{U_1}{U_2}\right)$

Risoluzione in 3 formule come al solito una sotto l'altra - senza riga vuota (probabilmente non funzionerà)

$g &= 10 \cdot \log_{10}\left(\left(\frac{U_1}{U_2}\right)^2\right)\\$ 
$g &= 10 \cdot 2 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \\$   
$g &= 20 \cdot \log_{10}\left(\frac{U_1}{U_2}\right)$


Risoluzione in 3 formule come al solito una sotto l'altra - con riga vuota (dovrebbe funzionare, ma non funziona)

$g &= 10 \cdot \log_{10}\left(\left(\frac{U_1}{U_2}\right)^2\right)\\$ 

$g &= 10 \cdot 2 \cdot \log_{10}\left(\frac{U_1}{U_2}\right) \\$   

$g &= 20 \cdot \log_{10}\left(\frac{U_1}{U_2}\right)$

(dovrebbe funzionare, ma non funziona) Inoltre la formula si estende nella colonna di destra


<margin>
Test per una formula lunga nel margine

$W = P \cdot t = \frac{U^2}{R} \cdot t = \qty{1}{\watt} \cdot \qty{1}{\hour}= \qty{1}{\watt\hour}$

$E = \frac{\qty{300}{\volt}}{\qty{0,15}{\milli\meter}} = \frac{\qty{300}{\volt}}{\qty{0,00015}{\meter}} = \qty{2000000}{\volt\per\meter} = \qty{2000}{\kilo\volt\per\meter}$

$R_{\mathrm{ges}} = R_1 + R_2 + R_3 + R_4 + \dots$

$R_{\mathrm{ges}} = R_1 + R_2 + R_3 + R_4 + = R_1 + R_2 + R_3 + R_4 +\dots$

$R_{\mathrm{ges}} = R_1 + R_2 + R_3 + R_4 + = R_1 + R_2 + R_3 + R_4 + = R_1 + R_2 + R_3 + R_4 +\dots$

</margin>


---

**Test di confronto:** Formule identiche nella colonna sinistra e destra. Le formule stesse differiscono per «textstyle» nel frac

$P_\text{EIRP} = P_\text{Sender} \cdot 10^{\frac{g_d-a+\qty{2,15}{\dB}}{\qty{10}{\dB}}}$

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}$


<margin>

$P_\text{EIRP} = P_\text{Sender} \cdot 10^{\frac{g_d-a+\qty{2,15}{\dB}}{\qty{10}{\dB}}}$

$P_\mathrm{EIRP} = P_\mathrm{S} \cdot 10^{\textstyle\frac{g_d - a + \qty{2,15}{\dB}}{\qty{10}{\dB}}}$

</margin>


---
.
.
.
.
AB

QUI

TESTO ORIGINALE
% ARK: TODO: Creare e inserire la foto della squadra svizzera 50Ohm

---

<margin>
[photo:329:n_team:50ohm.de-Team]
[photo:1009:n_team:Immagine simbolica come segnaposto per il team 50ohm.ch]
</margin>
   
**DA QUI TESTO ORIGINALE - SI PREGA DI LASCIARE INTATTO**

Congratulazioni! Hai completato con successo il corso. Se non l'hai ancora fatto, ora dovresti prepararti in modo mirato per l'esame di radioamatore utilizzando un'app di apprendimento o un simulatore d'esame. A questo scopo è adatto, ad esempio, l'[Hamradiotrainer](http://www.hamradiotrainer.de/), dove è possibile caricare le domande adatte per la Svizzera. Dovresti anche iscriverti all'esame il prima possibile, poiché i posti disponibili sono spesso limitati. Tutte le informazioni importanti sull'iscrizione e sullo svolgimento dell'esame le trovi sul [sito web dell'UFCOM](https://www.bakom.admin.ch/de/amateurfunk). Dopo aver superato l'esame presso l'UFCOM, puoi richiedere il tuo nominativo personale e partecipare ufficialmente all'attività radioamatoriale.

Questo corso ti è stato messo a disposizione gratuitamente dall'USKA ed è stato elaborato da molti [collaboratori e collaboratrici volontari del DARC](https://50ohm.de/infos.html#contributors) e adattato alle condizioni svizzere e reso disponibile in tre lingue nazionali da [collaboratori e collaboratrici volontari dell'USKA e dell'IGAFuA](https://50ohm.uska.ch/infos.html#contributors). L'USKA è l'organizzazione svizzera di radioamatori e rappresenta gli interessi delle radioamateur e dei radioamatori nei confronti delle autorità, della politica e di altri servizi radio. [Diventare membro dell'USKA](https://uska.ch/de/uska-beitreten/) significa sostenere attivamente questo lavoro: dalla formazione e promozione dei giovani allo sviluppo tecnico, fino alla salvaguardia delle nostre frequenze e modalità operative. Chi desidera preservare e sviluppare ulteriormente il radioamatorismo a lungo termine, trova nell'USKA la base organizzativa comune per farlo. Saremmo lieti se in futuro ti impegnassi nella nostra associazione e contribuissi insieme a noi a far progredire la comunità.

Il modo più semplice per entrare in contatto con altri radioamatori nella tua zona è cercare una sezione USKA. Su questa [pagina](https://uska.ch/de/funkamateure/die-uska/sektionen/) puoi trovare la sezione USKA (gruppo locale) più vicina. I membri sul posto possono facilitarti l'ingresso nel hobby e rispondere a molte domande pratiche. Perché non vai una volta a un incontro o a un raduno di una sezione USKA nelle vicinanze?

Non appena avrai superato l'esame, si aprirà una moltitudine di campi di gioco entusiasmanti in cui potrai sbizzarrirti. Dai contest all'autocostruzione, dalle comunicazioni d'emergenza alla radio portatile e all'aperto – per citarne solo alcuni – ci sono numerose attività con cui potrai occuparti come neo radioamatore o radioamatrice. Spesso vale il motto: *Dopo l'esame è prima dell'esame*, perché c'è ancora moltissimo da scoprire e da imparare, ben oltre il puro materiale d'esame. L'USKA e le sezioni USKA ti supportano in questo anche attraverso vari formati di formazione continua e scambio, come conferenze, corsi e organizzazione di contest. Inoltre, eventi come la *HAM RADIO* a Friedrichshafen sul Lago di Costanza con oltre 13'000 (nell'anno 2026) visitatori e visitatrici affini o la Surplus Party a Zofingen offrono ottime opportunità per lo scambio personale e per conoscere la comunità radioamatoriale. Un'altra bella occasione per incontrare molti radioamatori è l'USKA HAMFEST.

Buon divertimento con il tuo nuovo hobby, te lo auguriamo a nome del *team di 50ohm.ch*  

Sandy, HB3YPA e Mathias, HB9FRV
