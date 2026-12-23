# Stratégie de gestion des vidéos pour 50ohm.uska.ch

## 1. Objectif

Le site 50ohm.de du DARC contient des références à des vidéos pédagogiques principalement en allemand.

L'objectif est de rendre ces ressources accessibles aux utilisateurs francophones et italophones de la plateforme suisse, tout en :

- Conservant autant que possible les ressources originales.
- Garantissant la qualité pédagogique et la cohérence terminologique.
- Limitant les efforts de traduction et de maintenance.
- Vérifiant l'adéquation du contenu au contexte suisse.
- Permettant le remplacement ou la suppression des références aux vidéos non pertinentes pour la Suisse.

## 2. Solutions envisageables

| Solution | Qualité pédagogique | Effort |
|---|---|---|
| Conservation des liens avec indication de la langue originale | Faible | Négligeable |
| Traduction automatique des sous-titres par YouTube | Variable | Très faible |
| Production de sous-titres FR/IT par IA avec validation humaine | Bonne à très bonne | Modéré |
| Doublage audio FR/IT par IA | Potentiellement très bonne | Important |
| Remplacement par des vidéos équivalentes en FR/IT | Variable | Modéré |
| Production de nouvelles vidéos | Très bonne | Très important |
| Suppression des références aux vidéos non adaptées au contexte suisse | Sans objet | Faible |

## 3. Vérification de l'applicabilité au contexte suisse

Indépendamment de leur langue, les vidéos doivent faire l'objet d'une vérification de leur pertinence pour la formation et les examens suisses.

Une attention particulière doit être portée aux sujets suivants :

- Législation et réglementation nationales.
- Classes de licences.
- Conditions d'obtention d'une concession.
- Organisation et contenu des examens.
- Bandes de fréquences autorisées.
- Puissances d'émission autorisées.
- Droits et obligations des radioamateurs.
- Procédures administratives.
- Spécificités nationales des pratiques d'exploitation.

Pour chaque vidéo, les décisions suivantes doivent être possibles :

| Décision | Description |
|---|---|
| Conserver | Le contenu est applicable au contexte suisse. |
| Conserver avec remarque | Le contenu est essentiellement applicable, mais certaines différences doivent être signalées. |
| Remplacer | Une autre vidéo offre un contenu plus pertinent ou mieux adapté au public cible. |
| Supprimer | Le contenu n'est pas applicable au contexte suisse ou présente un risque de confusion. |
| À vérifier | L'applicabilité n'a pas encore été évaluée. |

La suppression concerne uniquement la référence à la vidéo dans la version suisse. La référence originale est conservée dans les données sources afin d'assurer la traçabilité et de faciliter les synchronisations ultérieures avec le DARC.

La décision de supprimer ou de remplacer une vidéo doit pouvoir être prise indépendamment pour chaque version linguistique.

## 4. Production de sous-titres traduits et validés

La production de sous-titres FR et IT constitue une solution offrant un bon compromis entre qualité pédagogique, coût et effort de maintenance.

Une partie de l'infrastructure de traduction existante du projet 50ohm pourrait être réutilisée.

### Processus proposé

1. Récupération des sous-titres allemands existants ou transcription de la vidéo avec un outil tel que Whisper.
2. Vérification et correction de la transcription allemande.
3. Traduction automatique vers le français et l'italien.
4. Application du glossaire technique et des règles de traduction du projet 50ohm.
5. Adaptation de la longueur des sous-titres et de leur synchronisation.
6. Validation linguistique et technique.
7. Génération des fichiers de sous-titres au format SRT ou WebVTT.
8. Transmission aux auteurs des vidéos pour publication sur la plateforme d'origine.

```mermaid
flowchart TD
    A[Vidéo originale allemande] --> B[Évaluation de l'applicabilité au contexte suisse]
    B --> C{Vidéo pertinente ?}
    C -->|Non| D[Supprimer ou remplacer la référence]
    C -->|Oui| E[Transcription allemande horodatée]
    E --> F[Correction de la transcription]
    F --> G[Pipeline de traduction 50ohm]
    H[Glossaire et règles de traduction] --> G
    G --> I[Sous-titres FR]
    G --> J[Sous-titres IT]
    I --> K[Validation FR]
    J --> L[Validation IT]
    K --> M[Publication]
    L --> M
```

### Avantages

- Pas de duplication des vidéos.
- Conservation des ressources originales.
- Cohérence terminologique avec les contenus écrits.
- Réutilisation de l'infrastructure de traduction existante.
- Mutualisation du travail entre le DARC et l'USKA.
- Possibilité d'ajouter d'autres langues ultérieurement.
- Pas de frais supplémentaires d'hébergement des vidéos.
- Possibilité de corriger les traductions indépendamment de la vidéo.

## 5. Présentation sur le site suisse

Les vidéos doivent être présentées de manière uniforme, avec un titre traduit et une indication explicite des langues disponibles.

### Exemple avec sous-titres validés

> **Le fonctionnement du transistor bipolaire**
>
> Vidéo originale en allemand — Sous-titres français validés.

### Exemple avec traduction automatique

> **Le fonctionnement du transistor bipolaire**
>
> Vidéo originale en allemand — Sous-titres disponibles par traduction automatique.

### Exemple sans traduction disponible

> **Le fonctionnement du transistor bipolaire**
>
> Vidéo disponible uniquement en allemand.

### Exemple avec des différences nationales

> **Les bandes de fréquences radioamateurs**
>
> Vidéo originale en allemand.
>
> **Remarque :** Certaines informations présentées dans cette vidéo concernent la réglementation allemande et ne sont pas applicables en Suisse. Se référer au contenu suisse du cours.

### Vidéo non applicable au contexte suisse

La référence à la vidéo n'est pas affichée dans la version suisse.

### Vidéo remplacée

La vidéo de remplacement est présentée à la place de la vidéo originale, avec indication de sa source et de sa langue.

## 6. Intégration des vidéos YouTube

Lorsqu'une vidéo YouTube est intégrée directement dans une page, il est possible de présélectionner la langue des sous-titres.

### Version française

```text
https://www.youtube.com/embed/VIDEO_ID?cc_load_policy=1&cc_lang_pref=fr
```

### Version italienne

```text
https://www.youtube.com/embed/VIDEO_ID?cc_load_policy=1&cc_lang_pref=it
```

Paramètres utilisés :

- `cc_load_policy=1` : activation des sous-titres par défaut.
- `cc_lang_pref` : langue préférée des sous-titres.

Ces paramètres ne garantissent pas la traduction automatique lorsque les sous-titres dans la langue demandée n'existent pas.

Documentation :

- [YouTube Embedded Player Parameters](https://developers.google.com/youtube/player_parameters)
- [Ajout de sous-titres aux vidéos YouTube](https://support.google.com/youtube/answer/2734796)

## 7. Intégration dans le modèle canonique

Les vidéos devraient être considérées comme des ressources pédagogiques multilingues, indépendantes du texte dans lequel elles sont référencées.

Les informations associées à chaque vidéo pourraient comprendre :

- Identifiant unique.
- Référence originale.
- Plateforme d'hébergement.
- Auteur.
- Langue originale.
- Titres dans les différentes langues.
- Langues des sous-titres disponibles.
- État de validation des sous-titres.
- Applicabilité au contexte suisse.
- Décision de conservation, de remplacement ou de suppression.
- Justification de la décision.
- Références de remplacement éventuelles.
- Remarques destinées aux utilisateurs.

### Exemple de structure YAML

```yaml
video:
  id: video_001
  provider: youtube
  video_id: VIDEO_ID
  author: DL2YMR
  original_language: de

  titles:
    de: "Der Bipolartransistor"
    fr: "Le transistor bipolaire"
    it: "Il transistor bipolare"

  applicability:
    ch:
      status: applicable
      reason: null

  localization:
    de:
      action: keep
      subtitles: original
      replacement: null
      note: null

    fr:
      action: keep
      subtitles: validated
      replacement: null
      note: null

    it:
      action: keep
      subtitles: automatic
      replacement: null
      note: null
```

### Valeurs possibles

#### Applicabilité au contexte suisse

- `pending` : à vérifier.
- `applicable` : applicable.
- `partially_applicable` : partiellement applicable.
- `not_applicable` : non applicable.

#### Action

- `keep` : conserver la référence.
- `keep_with_note` : conserver avec une remarque.
- `replace` : remplacer par une autre vidéo.
- `remove` : ne pas afficher la référence.

#### État des sous-titres

- `none` : aucun sous-titre disponible.
- `original` : sous-titres dans la langue originale.
- `automatic` : traduction automatique.
- `draft` : traduction produite, mais non validée.
- `validated` : traduction validée.

### Comportement du générateur

Le générateur doit tenir compte de l'applicabilité au contexte suisse et des décisions spécifiques à chaque langue.

- Une vidéo non applicable ou marquée `remove` n'est pas affichée.
- Une vidéo marquée `replace` est remplacée par la ressource spécifiée.
- Une vidéo marquée `keep_with_note` est accompagnée de la remarque correspondante.
- Les sous-titres disponibles déterminent les indications affichées et les paramètres du lecteur.
- Une vidéo dont l'applicabilité n'a pas encore été vérifiée doit être signalée dans les outils de revue.

Les décisions suisses doivent être conservées lors des mises à jour des contenus provenant du DARC.

## 8. Plan de mise en œuvre

### Phase 1 — Préparation du lancement

- Inventorier les vidéos référencées dans les contenus du DARC.
- Évaluer leur pertinence pour le contexte suisse.
- Supprimer les références non applicables.
- Identifier les vidéos nécessitant une remarque ou un remplacement.
- Traduire les titres et les descriptions.
- Vérifier la disponibilité des sous-titres.
- Indiquer clairement la langue originale et les possibilités de traduction automatique.

### Phase 2 — Amélioration de la qualité pédagogique

- Identifier les vidéos présentant le plus grand intérêt pédagogique.
- Produire progressivement des sous-titres FR et IT.
- Réutiliser le glossaire et le pipeline de traduction du projet 50ohm.
- Mettre en place un processus de validation.
- Collaborer avec les auteurs pour publier les sous-titres sur les vidéos originales.
- Rechercher des vidéos de remplacement lorsque cela est pertinent.

### Phase 3 — Enrichissement des ressources

- Évaluer les possibilités de doublage audio par IA.
- Rechercher des ressources pédagogiques complémentaires en français et en italien.
- Envisager la production de vidéos spécifiques au contexte suisse.
- Maintenir et actualiser les ressources existantes.

## 9. Collaboration entre le DARC et l'USKA

Une collaboration avec le DARC et les auteurs des vidéos permettrait de mutualiser les efforts de traduction et d'enrichir les ressources pédagogiques existantes.

L'USKA pourrait produire et valider les sous-titres FR et IT, tandis que les auteurs conserveraient la responsabilité de la publication et de la maintenance des vidéos originales.

Les sous-titres validés pourraient ainsi bénéficier à l'ensemble de la communauté radioamateur francophone et italophone, au-delà du seul contexte suisse.

Les autorisations de traduction, de publication des sous-titres et de production éventuelle de versions doublées devront être clarifiées avec les détenteurs des droits.

## 10. Recommandation

Adopter, dans un premier temps, une approche pragmatique consistant à conserver les vidéos originales pertinentes, à supprimer ou remplacer celles qui ne sont pas adaptées au contexte suisse et à exploiter les possibilités de sous-titrage existantes.

Dans un deuxième temps, mettre en place une production progressive de sous-titres FR et IT validés, en réutilisant l'infrastructure de traduction développée pour le projet 50ohm.

Cette approche offre un bon compromis entre qualité pédagogique, charge de travail, coût et maintenabilité.
