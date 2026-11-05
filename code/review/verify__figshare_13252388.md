VERIFY: RESOLVED
P1-1 RESOLVED bids/ has 32 subjects (sub-290201 ... sub-293601), one SNIRF each (32 files, no run entity); configs/figshare_13252388.json subject_regex `/(\d{6})\d*\.nirs$`, subjects_expected 32; participants.tsv 32 rows; README Participants: "Each subject is one infant test occasion (source file code)".
P1-2 RESOLVED task labels from task_regex `Raw NIRS files/([^/]+)/`: 21 x task-HandHeelTouch, 11 x task-HeelLance (file names in bids/sub-*/nirs); task-HandHeelTouch_events.json and task-HeelLance_events.json present; no task-unknown.

Context / checks
- STATE last line: gated_ok (2026-11-05T03:12:24Z); snapshot converter_commit 911207ec88.
- Not a NIRx tree (Homer .nirs, formats_seen nirs 32); NIRx header checks do not apply.
- P2-1/P2-2 also addressed by participants_note / events_note. No new P0 noticed.
