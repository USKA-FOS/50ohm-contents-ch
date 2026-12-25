## Signal différentiel et courants de gaine

* Idéalement, des courants de même amplitude mais opposés circulent dans l’âme et la gaine d’un câble coaxial
* Leur somme est nulle – signal purement différentiel
* Un signal différentiel pur empêche l’apparition de courants de gaine

---
## Signal de mode commun et courant de gaine

* Si la somme des courants n’est pas nulle, un signal de mode commun apparaît
* La composante de mode commun circule sur la surface extérieure de la gaine sous forme de courant de gaine
* Le courant de gaine génère une onde de gaine autour du câble

---
[question:AG425]

---
## Self de mode commun

* Un câble coaxial enroulé autour d’un noyau en ferrite supprime les courants de gaine
* Cette configuration est appelée self de mode commun

---
[question:AG426]

---
## Transformateur HF d’isolement pour la suppression des courants de gaine

* Alternative : transformateur HF d’isolement, où les enroulements primaire et secondaire ne sont pas connectés
* Le courant qui entre par une borne ressort presque intégralement par l’autre – la composante de mode commun est éliminée

<note>
Des capacités se forment entre les spires et entre les enroulements, ce qui empêche une suppression totale de la composante de mode commun
</note>

---
[question:AJ115]

--- style="font-size: 0.8em;"
## Tensions HF et courants de gaine

* En l’absence de signaux HF de mode commun : la gaine ne présente aucune tension haute fréquence par rapport à la terre
* Avec des signaux différentiels, le champ électrique se forme uniquement entre l’âme et la gaine
* Effet externe : les courants s’annulent – pas de courants de gaine
* Les courants de gaine sont directement liés aux tensions HF sur la gaine

---
## Antennes symétriques et tension sur la gaine

* Avec une antenne symétrique, chaque bras du dipôle présente une tension par rapport à la terre
* La connexion des bras de l’antenne aux conducteurs du câble coaxial induit une tension HF sur la gaine

---
## Influence de la mise à la terre sur les antennes

* Les antennes bien mises à la terre (par exemple une groundplane avec des radiaux accordés ou enterrés) présentent environ $\qty{0}{\volt}$ au point d’alimentation
* Les antennes groundplane mal mises à la terre peuvent être sensibles aux courants de gaine

---
## Couplage sans contact dans la gaine coaxiale

* Les courants de gaine peuvent apparaître par couplage sans contact
* Si un câble d’alimentation est placé parallèlement à un bras de dipôle, le champ proche de l’antenne se couple dans la gaine coaxiale

---
[question:AG427]

--- style="font-size: 0.7em;"
## Balun de tension / transformateur autotransformateur

<left>
[picture:447:a_mantelwellen_spannungsbalun:Structure d’un balun de tension]
</left>
<right>
* Pour des antennes parfaitement symétriques, un balun de tension peut équilibrer les courants dans le câble coaxial
* Transformateur autotransformateur typique : câble coaxial connecté au milieu et à une extrémité d’une bobine, antenne connectée aux deux extrémités de la bobine
</right>

---
## Transformation d’impédance 1:4

<left>
[picture:447:a_mantelwellen_spannungsbalun:Structure d’un balun de tension]
</left>
<right>
* Le doublement de la tension ($r = 2$) et la division par deux du courant produisent une transformation d’impédance 1:4
* Un câble coaxial de $\qty{50}{\ohm}$ est idéalement connecté à une antenne d’environ $\qty{200}{\ohm}$
</right>

---
[question:AG421]

---
[question:AG422]

--- style="font-size: 0.8em;"
## Limitations de la suppression des courants de gaine


* Le balun de tension ne fonctionne que si l’antenne connectée est réellement symétrique
* Une charge asymétrique peut favoriser les courants de gaine
* Un couplage sans contact via les champs proches électromagnétiques reste possible
* Une suppression supplémentaire des courants de gaine avec un espacement physique peut être utile

---
[question:AG428]

---
[question:AG429]
