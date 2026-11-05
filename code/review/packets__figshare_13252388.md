# Review packet: figshare_13252388

- cid: figshare:13252388 | family: homer_nirs | census format: nirs | device: unknown | licence: CC-BY-4.0 | census hours 12.88 | census participants unknown
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/figshare_13252388/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/911207ec88/scripts/fnirs_bids (commit 911207ec88)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/911207ec88/scripts/fnirs_bids/configs/figshare_13252388.json

## Gate report
```json
{
 "id": "figshare_13252388",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 961,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 672,
   "warning:JSON_KEY_RECOMMENDED": 289
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 32,
  "ok": 32,
  "data_exact": 32,
  "n_times_ok": 32,
  "time_equal": 32,
  "mne_ok": 32
 },
 "events": {
  "expected": 403,
  "tsv": 403,
  "src_stim_rows": 403,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 199,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 199,
 "bytes": 163518869,
 "subjects": 32,
 "hours": 12.879,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format nirs; formats seen {'nirs': 32, 'duplicates_by_fingerprint': 0, 'added_from_listing': 0, 'listing_copies': 0}; selected 32; ok 32; fail 0; subjects 32 (census measured unknown); hours 12.879; subject rules {'bids': 32}
- errors: 0
- first and last recordings (of 32):
  - {"bids": "sub-290201/nirs/sub-290201_task-HandHeelTouch_nirs.snirf", "n_times_src": 13592, "n_times_out": 13592, "n_ch_src": 42, "data_exact": true, "time_equal": true, "events_src": 21, "events_tsv": 21, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1359.2, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 42}}
  - {"bids": "sub-290301/nirs/sub-290301_task-HandHeelTouch_nirs.snirf", "n_times_src": 19401, "n_times_out": 19401, "n_ch_src": 42, "data_exact": true, "time_equal": true, "events_src": 21, "events_tsv": 21, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1940.1, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 42}}
  - {"bids": "sub-290401/nirs/sub-290401_task-HandHeelTouch_nirs.snirf", "n_times_src": 18987, "n_times_out": 18987, "n_ch_src": 42, "data_exact": true, "time_equal": true, "events_src": 19, "events_tsv": 19, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1898.7, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 42}}
  - {"bids": "sub-292901/nirs/sub-292901_task-HeelLance_nirs.snirf", "n_times_src": 9488, "n_times_out": 9488, "n_ch_src": 42, "data_exact": true, "time_equal": true, "events_src": 2, "events_tsv": 2, "events_from": "reader_stim", "fs": 10.0, "duration_s": 948.8, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 42}}
  - {"bids": "sub-293001/nirs/sub-293001_task-HeelLance_nirs.snirf", "n_times_src": 16700, "n_times_out": 16700, "n_ch_src": 42, "data_exact": true, "time_equal": true, "events_src": 3, "events_tsv": 3, "events_from": "reader_stim", "fs": 10.0, "duration_s": 1670.0, "pos_dim": 2, "mne_ok": true, "notes": ["Homer .nirs MATLAB v5", "aux channels in the source (.nirs aux) are not converted", "procResult (processed output) in the source is not converted"], "types": {"NIRSCWAMPLITUDE": 42}}
- aggregates over recordings: {'data_exact': 32, 'time_equal': 32, 'mne_ok': 32, 'optodes_differ_from_first_run': 0, 'pos_dim_2': 32, 'events_from_reader_stim': 32}

## Tree (top level + first subject; tree total 199 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-290201
- sub-290301
- sub-290401
- sub-290501
- sub-290601
- sub-290701
- sub-290801
- sub-290901
- sub-291001
- sub-291101
- sub-291201
- sub-291301
- sub-291501
- sub-291601
- sub-291701
- sub-291801
- sub-291901
- sub-292101
- sub-292201
- sub-292301

## dataset_description.json
```
{
  "Name": "Widespread nociceptive maps in the human neonatal somatosensory cortex - RAW DATA (fNIRS)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Laura Jones",
    "Madeleine Verriotis",
    "Robert Cooper",
    "Maria Pureza Laudiano-Dray",
    "Mohammed Rupawala",
    "Judith Meek",
    "Lorenzo Fabrizi",
    "Maria Fitzgerald"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.13252388.v3",
    "https://figshare.com/articles/dataset/Widespread_nociceptive_maps_in_the_human_neonatal_somatosensory_cortex_-_RAW_DATA/13252388",
    "https://doi.org/10.7554/elife.71655"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "911207ec88",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.13252388.v3",
      "URL": "https://figshare.com/articles/dataset/Widespread_nociceptive_maps_in_the_human_neonatal_somatosensory_cortex_-_RAW_DATA/13252388"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.7554/elife.71655)."
}

```
## participants.tsv
```
participant_id
sub-290201
sub-290301
sub-290401
sub-290501
sub-290601
sub-290701
sub-290801
sub-290901
sub-291001
sub-291101
sub-291201
sub-291301
sub-291501
sub-291601
sub-291701
sub-291801
sub-291901
sub-292101
sub-292201
sub-292301
sub-292401
sub-292501
sub-292601
sub-292701
sub-292801
sub-292901
sub-293001
sub-293101
sub-293201
sub-293401
sub-293501
sub-293601

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# Widespread nociceptive maps in the human neonatal somatosensory cortex - RAW DATA (fNIRS)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

Brain activity (fNIRS) was recorded following a clinically-required heel lance procedure or innocuous mechanical stimulation of the limbs (heel and hand) at the bedside in the neonatal unit at University College London Hospitals. Files are in .nirs format for use with Homer2 open access software. [...]

## Source

- Repository: figshare (figshare:13252388)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.13252388.v3
- URL: https://figshare.com/articles/dataset/Widespread_nociceptive_maps_in_the_human_neonatal_somatosensory_cortex_-_RAW_DATA/13252388
- Creators (repository metadata): Laura Jones; Madeleine Verriotis; Robert Cooper; Maria Pureza Laudiano-Dray; Mohammed Rupawala; Judith Meek; Lorenzo Fabrizi; Maria Fitzgerald
- Publication year: 2022
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.7554/elife.71655 (Widespread nociceptive maps in the human neonatal somatosensory cortex) [dataset config (reviewed)]

## Contents of this copy

- Recordings converted: 32 of 32 selected (nirs files in the release); subjects: 32; total duration: 12.879 h.
- fNIRS recording files found by the census, by format: {'nirs': 32}. Only the nirs files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'ds_store': 3, 'xlsx': 1}. They stay available from the source repository.
- Not converted: the demographics workbook (NIRS demographics.xlsx); Homer aux channels and processed procResult in the .nirs files.
- Tasks (BIDS task labels): HandHeelTouch, HeelLance.
- Wavelengths (census, nm): 780; 850.
- Signal type (census): Hb concentration (Homer procResult/dc); raw CW intensity (Homer .nirs d).
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 1344}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 32 converted subjects. Only participant_id is given as a column; see the notes below for what the release states about the participants.
- Each subject is one infant test occasion (source file code). Per-occasion demographics (gestational and postmenstrual age, postnatal age, sex, birth weight, head measures, delivery, Apgar, ward, ventilation, stimulation site) are in the source workbook NIRS demographics.xlsx and are not carried into participants.tsv.
- Paper values (Jones et al. 2022, eLife): thirty-two infants, 35-42 gestational weeks at birth, 0-7 days of age, 12 female.
- Census value, population: clinical: neonatal (source: metadata text).

## Conversion

- Homer .nirs files (MATLAB) were written to SNIRF 1.1: raw intensity `d` -> dataTimeSeries (dataType 1), `t` -> time, SD.MeasList -> measurementList, SD.Lambda -> wavelengths, SD.SrcPos/DetPos -> probe positions when non-zero, `s` onsets -> stim groups (CondNames when present). Durations are not stored in Homer `s`, so events.tsv duration is n/a.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 32 of 32 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: Homer .nirs MATLAB v5; aux channels in the source (.nirs aux) are not converted; procResult (processed output) in the source is not converted.

## Optode positions

- The source files store a flat 2-D probe layout (z = 0 or 2-D arrays only). optodes.tsv gives x, y of that layout with z n/a; these are layout coordinates, not anatomical positions.
- Census position class: (c) 2D layout only.

## Events

- 403 events over all runs, one events.tsv per run with events; trial_type is the stimulus name in the source file.
- trial_type is the Homer condition name (CondNames); conditions without onsets in the files (M, 2, Auditory) do not appear. value keeps the Homer stimulus value; -1 marks stimuli disabled in Homer (excluded), following the Homer convention, not stated by the release. Durations are not stored in Homer files (n/a).
- Condition labels found by the census: M; Foot tap; Hand tap; Lance; Control; Foot brush; 2; Auditory.


```
## sample sub-290201/nirs/sub-290201_task-HandHeelTouch_nirs.json
```
{
  "TaskName": "HandHeelTouch",
  "SamplingFrequency": 10.0,
  "NIRSChannelCount": 42,
  "NIRSSourceOptodeCount": 8,
  "NIRSDetectorOptodeCount": 8,
  "RecordingDuration": 1359.2,
  "RecordingType": "continuous"
}

```
## sample sub-290201/nirs/sub-290201_task-HandHeelTouch_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D8 780	NIRSCWAMPLITUDE	S1	D8	780.0	n/a	good
S2_D5 780	NIRSCWAMPLITUDE	S2	D5	780.0	n/a	good
S2_D6 780	NIRSCWAMPLITUDE	S2	D6	780.0	n/a	good
S3_D3 780	NIRSCWAMPLITUDE	S3	D3	780.0	n/a	good
S3_D5 780	NIRSCWAMPLITUDE	S3	D5	780.0	n/a	good
S3_D6 780	NIRSCWAMPLITUDE	S3	D6	780.0	n/a	good
S4_D5 780	NIRSCWAMPLITUDE	S4	D5	780.0	n/a	good
S4_D6 780	NIRSCWAMPLITUDE	S4	D6	780.0	n/a	good
S5_D5 780	NIRSCWAMPLITUDE	S5	D5	780.0	n/a	good
S5_D6 780	NIRSCWAMPLITUDE	S5	D6	780.0	n/a	good
S5_D7 780	NIRSCWAMPLITUDE	S5	D7	780.0	n/a	good
S6_D3 780	NIRSCWAMPLITUDE	S6	D3	780.0	n/a	good
S6_D4 780	NIRSCWAMPLITUDE	S6	D4	780.0	n/a	good
S6_D5 780	NIRSCWAMPLITUDE	S6	D5	780.0	n/a	good
S6_D7 780	NIRSCWAMPLITUDE	S6	D7	780.0	n/a	good
S7_D2 780	NIRSCWAMPLITUDE	S7	D2	780.0	n/a	good
S7_D3 780	NIRSCWAMPLITUDE	S7	D3	780.0	n/a	good
S7_D4 780	NIRSCWAMPLITUDE	S7	D4	780.0	n/a	good
S8_D1 780	NIRSCWAMPLITUDE	S8	D1	780.0	n/a	good
S8_D2 780	NIRSCWAMPLITUDE	S8	D2	780.0	n/a	good
S8_D4 780	NIRSCWAMPLITUDE	S8	D4	780.0	n/a	good
S1_D8 850	NIRSCWAMPLITUDE	S1	D8	850.0	n/a	good
S2_D5 850	NIRSCWAMPLITUDE	S2	D5	850.0	n/a	good
S2_D6 850	NIRSCWAMPLITUDE	S2	D6	850.0	n/a	good
S3_D3 850	NIRSCWAMPLITUDE	S3	D3	850.0	n/a	good
S3_D5 850	NIRSCWAMPLITUDE	S3	D5	850.0	n/a	good
S3_D6 850	NIRSCWAMPLITUDE	S3	D6	850.0	n/a	good
S4_D5 850	NIRSCWAMPLITUDE	S4	D5	850.0	n/a	good
S4_D6 850	NIRSCWAMPLITUDE	S4	D6	850.0	n/a	good
S5_D5 850	NIRSCWAMPLITUDE	S5	D5	850.0	n/a	good
S5_D6 850	NIRSCWAMPLITUDE	S5	D6	
```
## sample sub-290201/nirs/sub-290201_task-HandHeelTouch_events.tsv
```
onset	duration	trial_type	value
151.0	n/a	Foot brush	1.0
199.1	n/a	Foot brush	1.0
241.1	n/a	Foot brush	1.0
286.6	n/a	Foot brush	1.0
332.7	n/a	Foot brush	1.0
420.4	n/a	Foot brush	1.0
462.8	n/a	Foot brush	1.0
510.6	n/a	Foot brush	1.0
552.4	n/a	Foot brush	1.0
589.3	n/a	Foot brush	1.0
640.1	n/a	Foot brush	1.0
784.3	n/a	Foot tap	1.0
963.7	n/a	Foot tap	1.0
1008.6	n/a	Foot tap	1.0
1057.5	n/a	Foot tap	1.0
1092.7	n/a	Foot tap	1.0
1131.5	n/a	Foot tap	1.0
1175.8	n/a	Foot tap	1.0
1224.2	n/a	Foot tap	1.0
1263.4	n/a	Foot tap	1.0
1305.1	n/a	Foot tap	1.0

```
## sample sub-290201/nirs/sub-290201_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	0.0	-50.0	n/a	n/a	n/a	n/a
S2	source	80.0	-10.0	n/a	n/a	n/a	n/a
S3	source	60.0	-10.0	n/a	n/a	n/a	n/a
S4	source	80.0	-50.0	n/a	n/a	n/a	n/a
S5	source	60.0	-50.0	n/a	n/a	n/a	n/a
S6	source	40.0	-30.0	n/a	n/a	n/a	n/a
S7	source	20.0	-10.0	n/a	n/a	n/a	n/a
S8	source	0.0	-30.0	n/a	n/a	n/a	n/a
D1	detector	-3.0	0.0	n/a	n/a	n/a	n/a
D2	detector	0.0	-10.0	n/a	n/a	n/a	n/a
D3	detector	40.0	-10.0	n/a	n/a	n/a	n/a
D4	detector	20.0	-30.0	n/a	n/a	n/a	n/a
D5	detector	60.0	-30.0	n/a	n/a	n/a	n/a
D6	detector	80.0	-30.0	n/a	n/a	n/a	n/a
D7	detector	40.0	-50.0	n/a	n/a	n/a	n/a
D8	detector	20.0	-60.0	n/a	n/a	n/a	n/a

```
## sample sub-290201/nirs/sub-290201_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "Only a flat 2-D probe layout (x, y; z absent or 0) is stored in the source file; z is n/a. These are layout coordinates, not anatomical positions, so no unit is given."
}

```
