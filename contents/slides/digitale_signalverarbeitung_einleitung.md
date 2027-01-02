%ARK: Grundhelvetisierung durchgeführt

* Nell'ambito della tecnica radio, gli apparecchi che operano mediante elaborazione digitale del segnale sono chiamati apparecchi SDR.
* *SDR* sta per Software Defined Radio.
* In questi apparecchi almeno una parte dell'elaborazione del segnale è realizzata in software.
* Ciò comporta un vantaggio di costo e offre una grande flessibilità.

---
[question:EF603]
---
## Convertitore A/D

* Affinché i dati possano essere elaborati digitalmente, devono prima essere digitalizzati.
* A tal fine, il segnale analogico viene convertito in valori digitali mediante un convertitore analogico-digitale (convertitore A/D).

---
<left>
* In questo processo, il segnale analogico viene campionato a intervalli di tempo fissi e mappato in un intervallo di valori digitale (ad esempio da $\num{-128}$ a $\num{+127}$).
* I singoli valori del segnale misurati sono chiamati campioni (samples).
</left>
<right>
[picture:411:e_digitale_signalverarbeitung:Rappresentazione semplice di un'onda sinusoidale da $\num{16}$ campioni e $\num{7}$ valori]
</right>
<note>
* Maggiori informazioni seguiranno nel corso HB9
</note>

---
[question:EF602]
---
## Convertitore D/A

* Dopo l'elaborazione digitale del segnale, esso viene riconvertito in un segnale analogico mediante un convertitore digitale-analogico (convertitore D/A).

---
[question:EF601]
