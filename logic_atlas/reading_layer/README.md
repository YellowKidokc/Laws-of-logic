# Atlas reading layer

These eleven uploaded files hold 146 records keyed by CATALOG.csv ID.
Keep the original wording and generation status when reviewing a record.
Definitions, examples, questions, relations, references and confidence
are generated guidance. Confidence describes the supplied annotation.
It does not measure the truth of a document or the probability of a match.

Single and inbox reads keep the six ORBITS categories and also search for
entry names and detection cues, ignoring case. Each candidate in
classifications.json includes the full record and the first matching cue
per matching source line. Check use_when, do_not_use_when and failure_modes
before adopting a classification. Ambiguous phrases can match many entries.

Formal packets select entries by explicit ID. Each receives a classification.json
snapshot alongside the operation results. The packet index records families
and the catalog digest. Historical packets retain their original contents.
The uploaded status and routes describe an earlier snapshot. The job runner
controls executable operations. Restart the station after editing the catalog.
