# Video content management strategy for 50ohm.uska.ch

## 1. Objective

The DARC's 50ohm.de website contains references to educational videos, mainly in German.

The objective is to make these resources accessible to French-speaking and Italian-speaking users of the Swiss platform while:

- Retaining the original resources wherever possible.
- Ensuring educational quality and consistent terminology.
- Limiting translation and maintenance effort.
- Checking that the content is suitable for the Swiss context.
- Allowing references to videos that are not relevant to Switzerland to be replaced or removed.

## 2. Possible solutions

| Solution | Educational quality | Effort |
|---|---|---|
| Retain links and indicate the original language | Low | Negligible |
| YouTube automatic subtitle translation | Variable | Very low |
| AI-generated FR/IT subtitles with human validation | Good to very good | Moderate |
| AI audio dubbing in FR/IT | Potentially very good | High |
| Replace videos with equivalent FR/IT videos | Variable | Moderate |
| Produce new videos | Very good | Very high |
| Remove references to videos unsuitable for the Swiss context | Not applicable | Low |

## 3. Checking applicability to the Swiss context

Regardless of their language, videos must be checked for relevance to Swiss training and examinations.

Particular attention should be paid to:

- National laws and regulations.
- Licence classes.
- Requirements for obtaining a radio licence.
- Examination structure and content.
- Permitted frequency bands.
- Permitted transmitter power levels.
- Amateur radio operators' rights and obligations.
- Administrative procedures.
- National operating practices.

The following decisions must be possible for each video:

| Decision | Description |
|---|---|
| Keep | The content applies to the Swiss context. |
| Keep with a note | The content is largely applicable, but certain differences must be highlighted. |
| Replace | Another video provides more relevant content or better suits the target audience. |
| Remove | The content does not apply to the Swiss context or could cause confusion. |
| Pending assessment | Applicability has not yet been assessed. |

Removal affects only the reference to the video in the Swiss version. The original reference is retained in the source data to ensure traceability and facilitate subsequent synchronization with the DARC.

It must be possible to decide whether to remove or replace a video independently for each language version.

## 4. Producing translated and validated subtitles

Producing FR and IT subtitles offers a good balance between educational quality, cost and maintenance effort.

Part of the 50ohm project's existing translation infrastructure could be reused.

### Proposed process

1. Retrieve existing German subtitles or transcribe the video using a tool such as Whisper.
2. Check and correct the German transcription.
3. Translate automatically into French and Italian.
4. Apply the 50ohm project's technical glossary and translation rules.
5. Adjust subtitle length and timing.
6. Perform linguistic and technical validation.
7. Generate subtitle files in SRT or WebVTT format.
8. Send them to the video authors for publication on the original platform.

```mermaid
flowchart TD
    A[Original German video] --> B[Assess applicability to the Swiss context]
    B --> C{Relevant video?}
    C -->|No| D[Remove or replace the reference]
    C -->|Yes| E[Timestamped German transcription]
    E --> F[Correct the transcription]
    F --> G[50ohm translation pipeline]
    H[Glossary and translation rules] --> G
    G --> I[FR subtitles]
    G --> J[IT subtitles]
    I --> K[FR validation]
    J --> L[IT validation]
    K --> M[Publication]
    L --> M
```

### Advantages

- No duplication of videos.
- Preservation of the original resources.
- Terminology consistent with the written content.
- Reuse of the existing translation infrastructure.
- Shared effort between the DARC and the USKA.
- The option to add further languages later.
- No additional video hosting costs.
- Translations can be corrected independently of the video.

## 5. Presentation on the Swiss website

Videos must be presented consistently, with a translated title and an explicit indication of the available languages.

### Example with validated subtitles

> **How a bipolar transistor works**
>
> Original video in German — Validated French subtitles.

### Example with automatic translation

> **How a bipolar transistor works**
>
> Original video in German — Subtitles available through automatic translation.

### Example with no translation available

> **How a bipolar transistor works**
>
> Video available in German only.

### Example with national differences

> **Amateur radio frequency bands**
>
> Original video in German.
>
> **Note:** Some information in this video concerns German regulations and does not apply in Switzerland. Refer to the Swiss course content.

### Video not applicable to the Swiss context

The reference to the video is not displayed in the Swiss version.

### Replaced video

The replacement video is presented instead of the original, with its source and language indicated.

## 6. Embedding YouTube videos

When a YouTube video is embedded directly in a page, the subtitle language can be preselected.

### French version

```text
https://www.youtube.com/embed/VIDEO_ID?cc_load_policy=1&cc_lang_pref=fr
```

### Italian version

```text
https://www.youtube.com/embed/VIDEO_ID?cc_load_policy=1&cc_lang_pref=it
```

Parameters used:

- `cc_load_policy=1`: enable subtitles by default.
- `cc_lang_pref`: preferred subtitle language.

These parameters do not guarantee automatic translation when subtitles in the requested language do not exist.

Documentation:

- [YouTube Embedded Player Parameters](https://developers.google.com/youtube/player_parameters)
- [Adding subtitles to YouTube videos](https://support.google.com/youtube/answer/2734796)

## 7. Integration into the canonical model

Videos should be treated as multilingual educational resources, independent of the text in which they are referenced.

The information associated with each video could include:

- Unique identifier.
- Original reference.
- Hosting platform.
- Author.
- Original language.
- Titles in the different languages.
- Available subtitle languages.
- Subtitle validation status.
- Applicability to the Swiss context.
- Decision to keep, replace or remove the reference.
- Rationale for the decision.
- Possible replacement references.
- Notes for users.

### Example YAML structure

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

### Possible values

#### Applicability to the Swiss context

- `pending`: awaiting assessment.
- `applicable`: applicable.
- `partially_applicable`: partially applicable.
- `not_applicable`: not applicable.

#### Action

- `keep`: retain the reference.
- `keep_with_note`: retain with a note.
- `replace`: replace with another video.
- `remove`: do not display the reference.

#### Subtitle status

- `none`: no subtitles available.
- `original`: subtitles in the original language.
- `automatic`: automatic translation.
- `draft`: translation produced but not validated.
- `validated`: validated translation.

### Generator behaviour

The generator must take account of applicability to the Swiss context and language-specific decisions.

- A video that is not applicable or is marked `remove` is not displayed.
- A video marked `replace` is replaced by the specified resource.
- A video marked `keep_with_note` is accompanied by the corresponding note.
- Available subtitles determine the information displayed and the player parameters.
- A video whose applicability has not yet been assessed must be flagged in the review tools.

Swiss decisions must be preserved when updating content received from the DARC.

## 8. Implementation plan

### Phase 1 — Preparing for launch

- Inventory the videos referenced in the DARC content.
- Assess their relevance to the Swiss context.
- Remove references that do not apply.
- Identify videos requiring a note or replacement.
- Translate titles and descriptions.
- Check subtitle availability.
- Clearly indicate the original language and automatic translation options.

### Phase 2 — Improving educational quality

- Identify the videos with the greatest educational value.
- Gradually produce FR and IT subtitles.
- Reuse the 50ohm project's glossary and translation pipeline.
- Establish a validation process.
- Work with the authors to publish subtitles on the original videos.
- Find replacement videos where appropriate.

### Phase 3 — Expanding the resources

- Assess the possibilities for AI audio dubbing.
- Find additional educational resources in French and Italian.
- Consider producing videos specific to the Swiss context.
- Maintain and update existing resources.

## 9. Collaboration between the DARC and the USKA

Collaboration with the DARC and the video authors would allow translation efforts to be shared and existing educational resources to be expanded.

The USKA could produce and validate FR and IT subtitles, while the authors would retain responsibility for publishing and maintaining the original videos.

Validated subtitles could therefore benefit the entire French-speaking and Italian-speaking amateur radio community, beyond the Swiss context alone.

Permission to translate, publish subtitles and potentially produce dubbed versions must be clarified with the rights holders.

## 10. Recommendation

Initially, take a pragmatic approach: retain relevant original videos, remove or replace those unsuitable for the Swiss context, and use the existing subtitling options.

As a second step, progressively produce validated FR and IT subtitles, reusing the translation infrastructure developed for the 50ohm project.

This approach offers a good balance between educational quality, workload, cost and maintainability.
