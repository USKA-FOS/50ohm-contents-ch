Grazie alla sua semplicità costruttiva, il raddrizzatore a ponte è un circuito raddrizzatore molto utilizzato. Per realizzarlo servono un trasformatore e 4 diodi.

<latexonly>
Nella figura [ref:a_brueckenlgeichrichter] è mostrato un tale raddrizzatore a ponte.

<margin>
[picture:965:a_brueckenlgeichrichter:Raddrizzatore a ponte]
</margin>
</latexonly>

<webonly>
Nell'applet a lato è mostrato un tale raddrizzatore a ponte. Con la polarità mostrata della tensione del trasformatore $U_e$ o $U_s$, è possibile seguire l'andamento della corrente di carico e notare che essa scorre sempre nella stessa direzione attraverso la resistenza di carico $R$.

<margin>
[include:applet_gleichrichter_2]
</margin>
</webonly>

<tip>
[picture:67:a_brueckenlgeichrichter_2:Disposizione dei diodi nel raddrizzatore a ponte]
Nel raddrizzatore a ponte, i diodi sono orientati con i catodi verso il polo positivo e gli anodi verso il polo negativo. Si può quindi ricordare: le «linee» dei diodi si incontrano all'uscita positiva. Questa disposizione non deve essere confusa con un miscelatore ad anello di diodi, che incontreremo più avanti.
</tip>

[question:AD305]

---

Se dopo il raddrizzatore a ponte si collega un condensatore di carica $C_L$ e un filtro LC (cfr. figura [ref:a_netzteil_Ucs]), si ottiene un'ampiezza minore nella tensione continua pulsante in uscita. Abbiamo così un alimentatore convenzionale.

<margin>
[picture:66:a_netzteil_Ucs:Circuito raddrizzatore con filtro]
</margin>

Anche nel raddrizzatore a ponte, il condensatore si carica alla tensione di picco $\hat{U}$ della tensione secondaria $U_{\mathrm{sek}}$ del trasformatore.

$\hat{U}=U_{\mathrm{eff}}\cdot\sqrt{2}$

Inoltre, dobbiamo considerare se il trasformatore ha un rapporto di trasformazione $r$. Con questa conoscenza possiamo risolvere il seguente esercizio.

[question:AD306]

<indepth>
[photo:296: Brückengleichrichter Bauformen:Forme costruttive dei raddrizzatori a ponte]
È importante prestare attenzione alla marcatura dei terminali.

1. Raddrizzatore a ponte per alta corrente 26 MB 20 A ($\qty{200}{\volt}$, $\qty{25}{\ampere}$) in contenitore metallico per il montaggio diretto su un dissipatore
2. B80 C 5000/3300 significa: massima tensione di servizio $\qty{80}{\volt}$, carico capacitivo massimo $\qty{2500}{\micro\farad}$ con resistenza di protezione $R = \qty{1}{\ohm}$, corrente di carico continua massima: $\qty{5000}{\milli\ampere}$ con dissipatore, $\qty{3300}{\milli\ampere}$ senza dissipatore
3. Raddrizzatore a ponte BY 225 - contenitore speciale
4. Forma rotonda di un raddrizzatore a ponte B 80 C 1000
5. B40 C 1500 - è importante notare la sequenza modificata dei terminali
6. FPU 4M ($\qty{1000}{\volt}$, $\qty{4}{\ampere}$)
7. Sequenza dei terminali stampata nella plastica
</indepth>
