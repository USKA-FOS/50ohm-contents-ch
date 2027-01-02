## Sécurité lors des réparations

* Réparer ses propres appareils est pour beaucoup de radioamateurs une question d'honneur
* Ne pas oublier la sécurité – les dommages ne doivent pas être aggravés
* Porter des gants isolants d'une classe de protection suffisante
* Utiliser des outils isolés

---
## Recherche de panne et préparation

* La réparation commence toujours par la recherche de panne
* L'appareil est d'abord débranché du secteur avant d'être ouvert
* *Attention* : les condensateurs de l'alimentation restent chargés même sans courant secteur

---
## Tensions dangereuses

* Les alimentations à découpage pour les étages finaux à transistors peuvent présenter aux bornes des condensateurs des tensions supérieures à la tension nominale du secteur
* Pour les étages finaux à tubes, la tension est encore nettement plus élevée
* *Danger de mort !*

---
## Décharge des condensateurs

* Sans intervention, la charge se dissipe lentement – mais pas assez vite pour la sécurité
* Court-circuiter directement les condensateurs est dangereux et peut entraîner des électrocutions mortelles ou des incendies

---
## Décharge sûre avec une résistance

* La décharge s'effectue avec une résistance isolée de haute valeur – lentement et sûrement
* La résistance doit être dimensionnée pour la tension et la puissance : $P = \frac{U^2}{R}$, avec $\qty{400}{\volt}$ et $\qty{100}{\kilo\ohm}$, cela fait $\qty{1,6}{\watt}$
* Durée : environ cinq constantes de temps, avec $\qty{470}{\micro\farad}$ et $\qty{100}{\kilo\ohm}$, environ 4 minutes
* *Ensuite, vérifier qu'il ne reste plus de tension !*

---
[question:AK201]
