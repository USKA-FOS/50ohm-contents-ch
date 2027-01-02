## Larghezza di banda
<left>
* A differenza dell'AM, viene utilizzata meno della metà della larghezza di banda
* Massimo $\qty{2,7}{\kilo\hertz}$
* Corrisponde al segnale BF
</left>
<right>
[picture:743:e_bandbreite_am_ssb:Larghezza di banda di AM, USB e LSB]
</right>

---
[question:EE201]
---
[question:EE202]
---
[question:EJ210]

---

## Modulazione

<left>
* Tramite miscelazione e filtraggio
* Con la preselezione di USB e LSB viene scelta la frequenza portante
* Dal mixer risultano due frequenze
* Nel filtro di banda passa solo una frequenza
</left>
<right>
[picture:500:e_ssb_modulation:Schema a blocchi per la modulazione SSB con il metodo a filtro]
</right>

---
<left>
* Il trucco qui è che il filtro di banda ha solo una frequenza di risonanza
* Spostando la frequenza portante nell'oscillatore, viene fatto passare la banda laterale desiderata
</left>
<right>
[picture:500:e_ssb_modulation:Schema a blocchi per la modulazione SSB con il metodo a filtro]
</right>
---
<left>
Esempio LSB:
* Microfono: $\qty{300}{\hertz}$ - $\qty{3}{\kilo\hertz}$
* Oscillatore LSB: $\qty{9001,5}{\kilo\hertz}$
* Segnale DSB:<br/> a) $\qtyrange{8998,5}{9001,2}{\kilo\hertz}$<br/> b) $\qtyrange{9001,8}{9004,5}{\kilo\hertz}$
* Filtro: $\qty{9000}{\kilo\hertz}\pm\qty{1,5}{\kilo\hertz}$
* Segnale SSB:<br/> $\qtyrange{8998,5}{9001,2}{\kilo\hertz}$
</left>
<right>
[picture:831:e_ssb_modulation_lsb:Frequenze con il metodo a filtro per LSB]
[picture:940:e_ssb_modulation_lsb_spektrum:Spettro con il metodo a filtro per LSB]
</right>
<note>
* L'interruttore nell'immagine dovrebbe essere su LSB
* Viene fatto passare solo il segnale a)
* Il segnale SSB può essere nuovamente miscelato per un'emissione nella banda radioamatoriale
</note>
---
<left>
Esempio USB:
* Microfono: $\qty{300}{\hertz}$ - $\qty{3}{\kilo\hertz}$
* Oscillatore USB: $\qty{8998,5}{\kilo\hertz}$
* Segnale DSB:<br/> a) $\qtyrange{8995,5}{8998,2}{\kilo\hertz}$<br/> b) $\qtyrange{8998,8}{9001,5}{\kilo\hertz}$
* Filtro: $\qty{9000}{\kilo\hertz}\pm\qty{1,5}{\kilo\hertz}$
* Segnale SSB:<br/> $\qtyrange{8998,8}{9001,5}{\kilo\hertz}$
</left>
<right>
[picture:832:e_ssb_modulation_usb:Frequenze con il metodo a filtro per USB]
[picture:941:e_ssb_modulation_usb_spektrum:Spettro con il metodo a filtro per USB]
</right>
<note>
* Viene fatto passare solo il segnale b)
* Il segnale SSB può essere nuovamente miscelato per un'emissione nella banda radioamatoriale
</note>

---
[question:EE203]
---
[question:EE204]

---
### Segnale BF

<left>
* Per la voce basta tra $\qty{300}{\hertz}$ e $\qty{3000}{\hertz}$
* Corrisponde a $\qty{2,7}{\kilo\hertz}$
* Vengono utilizzati anche filtri più piccoli, ad es. $\qty{2,4}{\kilo\hertz}$
* Su molti TRX i filtri sono regolabili
</left>
<right>
* Se si utilizza un segnale BF con larghezza di banda maggiore, aumenta la larghezza di banda HF
* Dovrebbe essere evitato per non disturbare i segnali vicini
* Attenzione alla larghezza di banda massima nel piano delle bande
</right>

---
[question:EJ211]
<note>
* Se si tolgono i $\qty{300}{\hertz}$ inferiori della BF, si torna a $\qty{2,7}{\kilo\hertz}$
</note>
---
[question:EF310]
---
[question:EE207]

---
## Guadagno microfono
* Con la potenza BF viene controllata la potenza HF
* Un microfono troppo debole causa meno potenza d’uscita dal trasmettitore
* Un guadagno microfono troppo elevato può causare disturbi a stazioni su frequenze strettamente adiacenti

---
[question:EE206]
---
[question:EE205]
---
[question:EJ215]












