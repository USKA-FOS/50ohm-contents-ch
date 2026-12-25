## Spiegazione

Una resistenza di scarica ad alto valore ohmico serve per la scarica controllata dei condensatori degli alimentatori. Limita la corrente di scarica e riduce così il rischio di formazione di archi elettrici, danni ai componenti e pericolo elettrico.

### Perché una resistenza ad alto valore ohmico?

Durante la scarica di un condensatore, la corrente scorre attraverso la resistenza di scarica $R$. Questa viene dimensionata in modo che:

* la corrente iniziale rimanga limitata:

    $I_0 = \frac{U_0}{R}$

* non si verifichino picchi di corrente pericolosamente elevati,
* non si formino archi elettrici,
* i componenti e le piste siano protetti dal sovraccarico,
* la scarica avvenga comunque entro un tempo pratico.

Una resistenza a basso valore ohmico o un cortocircuito porterebbero invece a:

* correnti iniziali molto elevate,
* possibili danni al condensatore e alle piste,
* picchi di corrente e tensione incontrollati,
* aumento del rischio di incendio e lesioni

### Perché la potenza della resistenza deve essere sufficiente?

L'energia immagazzinata nel condensatore è:

$E = \frac{1}{2} \cdot C \cdot {U_0}^2$

Questa viene completamente convertita in calore nella resistenza durante la scarica.

La potenza dissipata iniziale è:

$P_0 = \frac{{U_0}^2}{R}$

Per $R = \qty{100}{\kilo\Ohm}$ e $U_0 = \qty{400}{\volt}$ si ottiene quindi una potenza di $P_0 = \qty{1,6}{\watt}$.

Pertanto la resistenza deve:

* avere una potenza nominale sufficiente,
* essere sovraccaricabile per breve tempo (funzionamento a impulsi),
* essere dimensionata termicamente in sicurezza per evitare surriscaldamento.
