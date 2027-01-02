La frequenza di un VFO dipende direttamente dalla sua tensione di servizio (tensione continua). Ciò è dovuto principalmente al fatto che il punto di funzionamento del transistor dell'oscillatore dipende dalla tensione di servizio.
Per ottenere la massima stabilità di frequenza di un VFO rispetto alle fluttuazioni della tensione di servizio, questa deve essere *stabilizzata* il più possibile mediante adeguate misure circuitali. La tensione di servizio di un VFO dovrebbe quindi essere indipendente dalle tensioni di servizio di altri stadi (stabilizzata) ed essere il più possibile *filtrata e disaccoppiata*. Ciò può essere ottenuto, ad esempio, mediante un regolatore di tensione fissa (cfr. figura [ref:a_osc_stab]).

[question:AD612]
[question:AD608]
[question:AD607]

<margin>
[picture:200:a_osc_stab:Regolatore di tensione fissa]
</margin>

---

Con una scarsa stabilizzazione della tensione di servizio, nei trasmettitori CW molto semplici può verificarsi un disturbo dell'altezza tonale, chiamato *Chirp*: all'inizio di ogni Dit o Dah, l'altezza tonale è inizialmente leggermente più alta o più bassa e poi si avvicina all'altezza tonale effettiva. La parola inglese «Chirp» significa letteralmente «cinguettio». Quando l'altezza tonale si avvicina dall'alto, l'effetto acustico ricorda effettivamente un cinguettio.

[question:AD609]

<margin>
Ecco un esempio di tale segnale di chirp:

[include:applet_chirp_1]

Un altro esempio, un QSO tra RA1OW e OM3YCY, in cui l'effetto chirp è chiaramente udibile nel secondo passaggio:

[include:applet_chirp_2]

</margin>