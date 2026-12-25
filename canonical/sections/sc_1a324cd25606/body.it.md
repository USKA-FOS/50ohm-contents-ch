% Semiconduttori II
% DF2DR 2024-08-19

Il materiale di base del nostro mondo moderno sono i *materiali* semiconduttori. Motivo sufficiente per occuparsene un po' più approfonditamente. I semiconduttori hanno una struttura reticolare cristallina, cioè i loro atomi sono disposti periodicamente.

<margin>
[picture:854:a_silizium_halbleiter:Cristallo semiconduttore di *silicio*]
</margin>

Tutti i *materiali* semiconduttori hanno due proprietà in comune:

---

Esiste un *intervallo di energia proibita*, che è una conseguenza della struttura periodica. Ciò significa che gli elettroni nel cristallo non possono assumere determinate energie. L'energia più alta che hanno gli elettroni legati agli atomi la chiamiamo *energia della banda di valenza*. Poiché però tutti gli elettroni sono legati agli atomi del reticolo, non possono contribuire al flusso di corrente. Ci sono altri stati energetici che gli elettroni possono raggiungere: si trovano nella *banda di conduzione*, che si trova al di sopra del bordo della banda di valenza per un ammontare pari all'intervallo proibito. Gli elettroni nella banda di conduzione possono contribuire al flusso di corrente se applichiamo una *tensione* al campione di semiconduttore. Per farlo necessitano di un'energia maggiore dell'intervallo di energia proibita. Questa energia possono assorbirla sotto forma di energia termica, motivo per cui i semiconduttori ad alta purezza sono ottimi isolanti a basse temperature.

[question:AB104]

<margin>
L'energia dell'intervallo proibito è determinata dalla composizione chimica del semiconduttore. Rispetto al Si, il Ge ha un'energia di intervallo proibita nettamente minore, GaAs e InP una leggermente maggiore e GaN una molto maggiore.
</margin>

Il *silicio* (Si) e il *germanio* (Ge) sono *semiconduttori elementari* (come del resto anche il diamante, che è carbonio cristallino). Esistono però anche composti chimici che sono semiconduttori (*semiconduttori composti*), come l'arseniuro di gallio (GaAs), il fosfuro di indio (InP) o anche il nitruro di gallio (GaN).

---

I *materiali* con intervallo di energia proibita vengono definiti semiconduttori solo se sono inoltre *drogabili*. La loro *conduttività* può essere modificata entro ampi limiti mediante l'impurificazione mirata del *materiale* semiconduttore ad alta purezza. Così, l'arsenico (As), rispetto ai semiconduttori elementari, ha un elettrone in più nel guscio elettronico esterno. Questo elettrone può diventare molto facilmente e con poca energia un elettrone libero nella banda di conduzione. Un tale *drogaggio* lo chiamiamo *drogaggio di tipo N*.

<margin>
[picture:855:a_n_dotierung:*Drogaggio* di tipo N]
</margin>

---

Ma cosa succede se impurifichiamo il semiconduttore con un *materiale* che ha un elettrone in meno nel guscio elettronico esterno? Una tale lacuna elettronica la chiamiamo *lacuna*. Poiché l'atomo prima era neutro, la lacuna elettronica ha una carica positiva. Le lacune possono anch'esse muoversi nel cristallo e contribuire a un flusso di corrente. Un tale *drogaggio* lo chiamiamo *drogaggio di tipo P*.

<margin>
[picture:856:a_p_dotierung:*Drogaggio* di tipo P]
</margin>

Riassumendo possiamo affermare:
* Il *drogaggio* di tipo N genera nel semiconduttore un eccesso di elettroni.
* Il *drogaggio* di tipo P genera nel semiconduttore un eccesso di lacune.

[question:AB105]
[question:AB106]
[question:AB107]

---

Se si combinano in un cristallo, ma spazialmente separate, zone *drogate di tipo P* e *drogate di tipo N*, nel piano di contatto avviene uno scambio di portatori di carica: gli elettroni si muovono dalla regione drogata di tipo N verso la regione drogata di tipo P, le lacune si muovono dalla regione drogata di tipo P verso la regione drogata di tipo N. Questo movimento di portatori di carica, causato dalle differenze di densità di elettroni e lacune, lo chiamiamo corrente di *diffusione*.

Questa separazione di carica genera d'altra parte un *campo elettrico* con effetto opposto, che porta a una corrente di campo. In equilibrio (senza *tensione* applicata dall'esterno) gli effetti della *diffusione* e del *campo elettrico* si bilanciano esattamente. Tra le zone P e N si forma una regione senza portatori di carica liberi, che viene chiamata *zona di svuotamento* o *strato di sbarramento*. Una tale struttura costituisce un *diodo* pn.

[question:AB108]

<margin>
[picture:857:a_pn_uebergang:Giunzione PN]
</margin>

---

Ora applichiamo dall'esterno una *tensione* che è più positiva nella regione P (*anodo*) che nella regione N (*catodo*). L'*elettrodo* positivo attrae elettroni attraverso la zona di svuotamento e l'*elettrodo* negativo attrae lacune. La zona di svuotamento viene ridotta, si verifica un flusso di corrente. Questo rappresenta il funzionamento in *verso diretto*.

<margin>
[picture:956:a_pn_uebergang_mit_spannung:Giunzione PN con *tensione* esterna]
</margin>

[question:AC402]

---

Se ora invertiamo la *tensione*, la zona di svuotamento si allarga, il flusso di corrente si arresta. Questo è il funzionamento in *inversa* del *diodo*.

<margin>
[picture:957:a_pn_uebergang_mit_spannung:Giunzione PN con *tensione* esterna]
</margin>


[question:AB109]