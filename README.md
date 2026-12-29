[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000721-blue)](https://doi.org/10.82901/nemar.nm000721)

# Widespread nociceptive maps in the human neonatal somatosensory cortex - RAW DATA

This BIDS-NIRS conversion contains raw continuous-wave fNIRS intensity recordings from 32 newborn infants. Each infant has one SNIRF recording. The 32 recordings cover two tasks and have no separate session directories.

## Source

Laura Jones, Madeleine Verriotis, Robert Cooper, Maria Pureza Laudiano-Dray, Mohammed Rupawala, Judith Meek, Lorenzo Fabrizi and Maria Fitzgerald published the data on [Figshare, version 3](https://doi.org/10.6084/m9.figshare.13252388.v3) under CC-BY-4.0 (see `LICENSE`). Please cite the data release and the [eLife paper](https://doi.org/10.7554/elife.71655).

All 32 Homer recordings from `Raw NIRS files.zip` were converted to SNIRF 1.1. The conversion kept the intensity samples and time vectors without filtering or resampling. It omitted Homer auxiliary channels and processed results. `participants.tsv` gives six fields for each infant, defined in `participants.json`. The original files are not included.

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

## Channel quality

All 1,344 channel entries were measured. Twelve entries in 6 of the 32 recordings are marked `bad` in the channels tables: their light level is below 1% of the usual level of the recording (median over its channels) in at least half of the one-second windows, and neither of two tests found a heartbeat. They are S2-D5 850 nm in sub-290201; S2-D5, S4-D5 and S5-D6 850 nm in sub-290401; S3-D6 850 nm in sub-292301; S5-D6 at both wavelengths in sub-292601; S3-D6 850 nm in sub-293401; and S2-D5 and S3-D6 at both wavelengths in sub-293501.

S5-D6 at both wavelengths in sub-292801 is as dark, but the second test found the heartbeat, so it stays good. Check it before use.

The first test looks for a peak at the pulse frequency in the spectrum of the channel. Newborn hearts beat fast, so it searched 1.5 to 3.4 Hz; it could be used in 31 of the 32 recordings, including all with dark channels. The second test compares the channel with the common pulse of the bright channels; it found the pulse in all 21 bright channels taken as a control. A missing heartbeat alone is weak evidence here: the first test also found none in 142 channels that are not dark. These stay good, and the marks rest on the low light first.

## Conversion and quality checks

The conversion script `code/conversion/run.sh` expects a separately downloaded source release. The original conversion checks in `code/review/conv_conversion_report.json` compare sample values and time vectors for all 32 recordings. The [NeuralReport summary](derivatives/neuralreport/README.md) and [HTML report](derivatives/neuralreport/report.html) describe signal quality.
