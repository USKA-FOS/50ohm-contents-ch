## Segnale differenziali e correnti sulla calza

* Idealmente, nel conduttore interno ed esterno di un cavo coassiale scorrono correnti di uguale intensità ma opposte
* La loro somma è zero – segnale differenziale puro
* Un segnale differenziale puro impedisce la formazione di correnti sulla calza

---
## Segnale di modo comune e corrente sulla calza

* Se la somma delle correnti è diversa da zero, si genera un segnale di modo comune
* La componente di modo comune scorre sulla superficie esterna del conduttore esterno come corrente sulla calza
* La corrente sulla calza genera un'onda sulla calza attorno al cavo

---
[question:AG425]

---
## Induttanza di modo comune

* Un cavo coassiale avvolto attorno a un nucleo di ferrite sopprime le correnti sulla calza
* Questa configurazione è chiamata induttanza di modo comune

---
[question:AG426]

---
## Trasformatore HF di isolamento come induttanza di modo comune

* Alternativa: trasformatore HF di isolamento, in cui gli avvolgimenti primario e secondario non sono collegati
* La corrente che entra in un polo esce quasi uguale dall'altro – la componente di modo comune viene eliminata

<note>
Tra le spire e tra gli avvolgimenti si formano capacità che non permettono di sopprimere completamente la componente di modo comune
</note>

---
[question:AJ115]

--- style="font-size: 0.8em;"
## Tensioni HF e correnti sulla calza

* In assenza di segnali HF di modo comune: il conduttore esterno non presenta tensione ad alta frequenza rispetto a terra
* Con segnali differenziali, il campo elettrico si forma esclusivamente tra conduttore interno ed esterno
* Effetto esterno: le correnti si annullano – niente correnti sulla calza
* Le correnti sulla calza sono direttamente collegate alle tensioni HF sul conduttore esterno

---
## Antenne simmetriche e tensione sul conduttore esterno

* In un'antenna simmetrica, ogni braccio del dipolo presenta una tensione rispetto a terra
* Collegare i bracci dell'antenna ai conduttori del cavo coassiale porta a una tensione HF sul conduttore esterno

---
## Influenza della messa a terra nelle antenne

* Antenne ben messe a terra (ad es. groundplane con radiali accordati o interrati) hanno circa $\qty{0}{\volt}$ al punto di alimentazione
* Antenne groundplane mal messe a terra possono essere suscettibili alle correnti sulla calza

---
## Accoppiamento senza contatto nello schermo coassiale

* Le correnti sulla calza possono formarsi per accoppiamento senza contatto
* Se un cavo di alimentazione viene fatto passare parallelamente a un braccio del dipolo, il campo vicino dell'antenna si accoppia nello schermo coassiale

---
[question:AG427]

--- style="font-size: 0.7em;"
## Balun di tensione / autotrasformatore

<left>
[picture:447:a_mantelwellen_spannungsbalun:Struttura di un balun di tensione]
</left>
<right>
* Con antenne completamente simmetriche, un balun di tensione può simmetrizzare le correnti nel cavo coassiale
* Autotrasformatore tipico: cavo coassiale collegato al centro e a un'estremità di una bobina, antenna collegata a entrambe le estremità della bobina
</right>

---
## Trasformazione d'impedenza 1:4

<left>
[picture:447:a_mantelwellen_spannungsbalun:Struttura di un balun di tensione]
</left>
<right>
* Raddoppio della tensione ($r = 2$) e dimezzamento della corrente portano a una trasformazione d'impedenza 1:4
* A un cavo coassiale da $\qty{50}{\ohm}$ si collega idealmente un'antenna di circa $\qty{200}{\ohm}$
</right>

---
[question:AG421]

---
[question:AG422]

--- style="font-size: 0.8em;"
## Limitazioni dell'induttanza di modo comune


* Il balun di tensione funziona solo se l'antenna collegata è effettivamente simmetrica
* Un carico asimmetrico può favorire le correnti sulla calza
* L'accoppiamento senza contatto attraverso i campi elettromagnetici vicini rimane possibile
* Un'ulteriore induttanza di modo comune con distanza spaziale può essere d'aiuto

---
[question:AG428]

---
[question:AG429]
