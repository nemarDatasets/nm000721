# Widespread nociceptive maps in the human neonatal somatosensory cortex - RAW DATA

This BIDS-NIRS conversion contains raw continuous-wave fNIRS intensity recordings from 32 newborn infants. Each infant has one SNIRF recording. The 32 recordings cover two tasks and have no separate session directories.

## Source

Laura Jones, Madeleine Verriotis, Robert Cooper, Maria Pureza Laudiano-Dray, Mohammed Rupawala, Judith Meek, Lorenzo Fabrizi and Maria Fitzgerald published the data on [Figshare, version 3](https://doi.org/10.6084/m9.figshare.13252388.v3) under CC-BY-4.0 (see `LICENSE`). Please cite the data release and the [eLife paper](https://doi.org/10.7554/elife.71655).

All 32 Homer recordings from `Raw NIRS files.zip` were converted to SNIRF 1.1. The conversion kept the intensity samples and time vectors without filtering or resampling. It omitted Homer auxiliary channels and processed results. Six demographic fields from `NIRS demographics.xlsx` accompany the participant labels in `participants.tsv` and are defined in `participants.json`. The original ZIP and workbook remain on Figshare and are omitted here to avoid duplicating the source material.

Each BIDS subject label uses the public numeric test code with a `sub-` prefix. This release contains no separate subject mapping table.

## Acquisition and channel counts

The investigators recorded at 10 Hz with a Gowerlabs NTS system and a custom textile cap from EasyCap. The paper counts 21 source–detector pairs formed by eight sources and eight detectors. Each pair contributes one intensity measurement at 780 nm and one at 850 nm. Each SNIRF file and its channels table therefore contain 42 `NIRSCWAMPLITUDE` channels at 10 Hz. Together the recordings span 12.879 hours.

## Tasks and events

The task labels follow the two folders in the source archive.

| BIDS task | Source folder | Recordings | Event labels and counts |
| --- | --- | ---: | --- |
| `HandHeelTouch` | `Hand_Heel Touch` | 21 | Foot tap (184), Hand tap (117), Foot brush (80) |
| `HeelLance` | `Heel Lance` | 11 | Lance (12), Control (10) |

The 403 event rows include excluded triggers. The `trial_type` column gives the source condition and `value` gives the Homer stimulus amplitude. Of these rows, 361 have value 1.0 and 42 have value −1.0 (23 foot taps, 15 hand taps and 4 foot brushes). Figshare explains the exclusion flag in these words.

> Triggers currently 'excluded' (dashed lines) during heel or hand touches, denote those during which movement of the baby was observed.

The authors removed accidental triggers before release. Event counts describe markers, not the number of infants or trials used in the paper.

## Ethics

The following excerpt comes from the human subjects statement in the eLife paper.

> Ethical approval for this study was given by the NHS Health Research Authority (London - Surrey Borders) and the study conformed to the standards set by the Declaration of Helsinki. Informed written parental consent was obtained before each study (REC no: 11/LO/0350; NIHR Portfolio Study ID: 12036).

## Conversion and quality checks

The conversion script `code/conversion/run.sh` expects a separately downloaded source release. The original conversion checks in `code/review/conv_conversion_report.json` compare sample values and time vectors for all 32 recordings. The [NeuralReport summary](derivatives/neuralreport/README.md) and [HTML report](derivatives/neuralreport/report.html) describe signal quality.

## History note

An earlier commit contained `sourcedata/subject_map.tsv` with identical codes in both columns (no external or identifying mapping); it has been removed from the current `HEAD`.
