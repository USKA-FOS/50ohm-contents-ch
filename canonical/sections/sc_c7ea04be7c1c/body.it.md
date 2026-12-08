Un vecchio detto dei radioamatori afferma che il miglior amplificatore ad alta frequenza è l'antenna. Nei primi anni della tecnica radiofonica, essa era l'unico «amplificatore», non esisteva elettronica amplificante. Nel 1907 arrivò la valvola termoionica - un componente molto efficace, ma piuttosto grande e poco efficiente. Già dagli anni Venti, la scienza sognava componenti di funzione simile, in cui tutto avvenisse all'interno di un corpo solido (semiconduttore), non nel vuoto. Il primo componente in cui ciò riuscì anche praticamente fu nel 1947/1948 il *transistor bipolare*, che è anche oggetto delle domande d'esame.

[question:EC602]

<indepth>
Il *transistor bipolare* in inglese è anche chiamato BJT: Bipolar Junction Transistor, in tedesco transistor bipolare a strato di sbarramento.
</indepth>

La funzione ideale di tutti i tipi di transistor, e anche della valvola termoionica, è quella di una *sorgente di corrente controllata in tensione*: con una variazione di tensione il più piccola possibile all'ingresso si deve ottenere una variazione di corrente il più grande possibile all'uscita.

Il transistor bipolare ha tre terminali, chiamati emettitore, base e collettore. L'emettitore invia portatori di carica nella base - nel transistor bipolare NPN sono *elettroni*, nel transistor bipolare PNP lacune, anche chiamate *buche*. La fisica dietro questi termini la discuteremo solo nella sezione [sec:transistor_2]. Questi portatori di carica attraversano la base e vengono raccolti nuovamente dal collettore.

---

La figura [ref:e_npn_pnp_symbol] mostra i simboli di circuito dei transistor NPN e PNP. L'elettrodo dell'emettitore lo riconosciamo da una freccia, che nel transistor PNP punta verso la base e nel transistor NPN punta lontano dalla base.

<margin>
[picture:864:e_npn_pnp_symbol:Simboli transistor NPN e PNP]
</margin>

[question:EC605]
[question:EC606]
[question:EC607]
[question:EC608]
[question:EC609]

---

I transistor bipolari sono composti da due diodi - il diodo emettitore-base e il diodo base-collettore.
In funzionamento attivo, il diodo emettitore-base è sempre polarizzato in direzione di conduzione. Nel transistor NPN, il potenziale alla base deve quindi essere più positivo di quello dell'emettitore, nel transistor PNP più negativo. Il diodo base-collettore è polarizzato in polarizzazione inversa. A tal fine, il potenziale del collettore nel transistor NPN deve essere scelto più positivo della base, nel transistor PNP più negativo.

<tip>
La funzione del transistor si manifesta però solo se la zona di base tra emettitore e collettore è larga al massimo pochi micrometri. Quindi non possiamo creare un transistor saldando insieme due diodi separati.
</tip>

La tensione minima alla giunzione emettitore-base dipende dal semiconduttore utilizzato. In un transistor NPN al silicio, la base deve essere circa $\qty{0,6}{\volt}$ più positiva dell'emettitore, nel transistor PNP al silicio circa $\qty{0,6}{\volt}$ più negativa. Questa tensione è indicata come tensione base-emettitore $U_\mathrm{BE}$.

[question:EC610]
[question:EC612]
[question:EC613]
[question:EC614]
[question:EC615]

---

<margin>
[picture:863:e_npn_i_u:Correnti e tensioni su un transistor NPN]
</margin>

---

Le correnti e le tensioni su un transistor NPN sono rappresentate nella figura [ref:e_npn_i_u]. La tensione base-emettitore $U_\mathrm{BE}$ la conosciamo già. Esistono inoltre la tensione collettore-base $U_\mathrm{CB}$ e la tensione collettore-emettitore $U_\mathrm{CE}$. La corrente di collettore $I_\mathrm{C}$ dipende esponenzialmente dalla tensione base-emettitore:

$I_\mathrm{C} = I_\mathrm{S}\ e^{\frac{U_\mathrm{BE}}{U_\mathrm{T}}}$

$U_\mathrm{T}$ a temperatura ambiente è circa $\qty{26}{\milli\volt}$.

<indepth>
$I_\mathrm{S}$ indica la cosiddetta corrente di saturazione inversa di un transistor bipolare. È un parametro caratteristico del componente ed è strettamente correlato al diodo emettitore-base. Si tratta di una piccolissima corrente di dispersione che scorre attraverso il transistor anche quando il tratto base-emettitore non è conduttivo.
</indepth>

La corrente di base $I_\mathrm{B}$ in ampi intervalli di funzionamento ha la stessa dipendenza dalla tensione della corrente di collettore, cosicché il rapporto tra corrente di collettore e corrente di base è costante:

$\frac{I_\mathrm{C}}{I_\mathrm{B}} = B$

*$B$* è il guadagno di corrente (per la precisione, il guadagno di corrente in configurazione a emettitore comune). Spesso è più pratico immaginare il transistor come un componente controllato in corrente, anche se fisicamente non è così. Il guadagno di corrente nei transistor pratici è $50 \dots 350$.

<tip>
Per il controllo in corrente del transistor bipolare esiste un'antica analogia, in cui giocano un ruolo un canale d'acqua grande e uno piccolo, una paratoia nel canale grande e una valvola di controllo. I più anziani tra noi forse la ricordano ancora dal «Piccolo radiotecnico» della casa editrice Kosmos...
  
[picture:835:e_transistor_wehr_geschlossen:Canale di controllo chiude completamente la paratoia]
  
Inizialmente non scorre acqua nel canale piccolo. La paratoia nel canale grande è chiusa, quindi anche lì non scorre acqua.
  
[picture:837:e_transistor_wehr_halb_offen:Canale di controllo apre la paratoia a metà]

Poi l'acqua inizia a scorrere nel canale piccolo, il canale di controllo. L'acqua solleva la valvola, che a sua volta aziona la paratoia - anche nel canale principale inizia a scorrere acqua.
  
[picture:836:e_transistor_wehr_geoeffnet:Canale di controllo apre completamente la paratoia]

Ora scorre più acqua nel canale di controllo, la valvola viene sollevata ulteriormente, la paratoia nel canale principale si apre completamente.
</tip>

[question:EC603]

La corrente di emettitore $I_E$ è la somma della corrente di collettore e della corrente di base:

$I_\mathrm{E} = I_\mathrm{C} + I_\mathrm{B}$

[question:EC611]

Il punto di lavoro in tensione dei transistor è solitamente indicato tramite la tensione collettore-emettitore:

$U_\mathrm{CE} = U_\mathrm{CB} + U_\mathrm{BE}$

Oltre ai transistor bipolari qui trattati prevalentemente, esistono soprattutto anche i *transistor ad effetto di campo*, che funzionano fisicamente in modo diverso, ma hanno all'esterno la stessa funzione di base (sorgente di corrente controllata in tensione). Nella forma dei MOSFET dominano la nostra elettronica, poiché sono presenti a milioni o miliardi nei circuiti integrati dell'elettronica digitale.

<indepth>
MOSFET sta per *metal-oxide-semiconductor field effect transistor*, in tedesco transistor ad effetto di campo metallo-ossido-semiconduttore
</indepth>

[question:EC604]

I transistor possono essere utilizzati non solo come amplificatori, ma anche come interruttori (di corrente) (corrente acceso/spento) o anche, a piccole tensioni in uscita, come resistenza controllabile. Quest'ultima funzione è realizzata soprattutto con transistor ad effetto di campo.

[question:EC601]
