### DDS

[picture:1082:a_oszillator_dds:Schema a blocchi di una sintesi digitale diretta (DDS)]

* Generazione di segnali periodici, a banda limitata, con alta risoluzione in frequenza
* Stato dell'arte per la generazione di segnali
* La frequenza è regolabile in modo molto fine
* FM e PM possono essere generate direttamente

--- style="font-size: smaller;"
[picture:1082:a_oszillator_dds:Schema a blocchi di una sintesi digitale diretta (DDS)]

* Un generatore di clock a frequenza fissa fa incrementare un contatore di indirizzi
* In caso di overflow, il contatore di indirizzi riparte dall'inizio
* Da una tabella di ricerca sinusoidale viene emesso un valore sinusoidale digitale predefinito
* Questo valore viene convertito in un segnale analogico tramite un registro in un convertitore D/A

<note>
Il principio di funzionamento non è rilevante per l'esame, solo lo schema a blocchi deve essere riconosciuto
</note>

---
[question:AD620]