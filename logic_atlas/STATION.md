# Windows station

Try coach_example.txt with **1 Read Document.bat**. Both document modes
include reasoning analysis and save coach.md and coach.json in each packet.
The coach uses fixed English cues and up to two preceding sentences within
a paragraph. Quotations, headings and complex sentences can mislead it.
Check the extracted source before revising. Formal JSON jobs run separately.

See [the shared reading layer](reading_layer/README.md) for the 146 Atlas
classifications used alongside ORBITS and the formal job results.

Extract the entire ZIP to a writable directory. Install Python 3.10+ with
the Windows launcher or Python on PATH. For text PDFs install pypdf with
`py -3 -m pip install pypdf`. Scans require separate OCR.

Double-click **1 Read Document.bat**, paste a local file path and choose an
output directory. Enter uses OUTBOX. Save web pages as HTML first.
UTF-8 TXT, Markdown, HTML, Word DOCX body paragraphs and text PDFs produce
an English keyword review. Check each passage against source.txt. Categories
can overlap. The rules are provisional and cannot establish truth.
Open the Markdown report in Obsidian to print or export it.

Double-click **2 Run Inbox.bat** after placing files in INBOX.
Edit station.json to change either folder. Relative settings use the station
directory. Keep output outside the inbox. Optional INBOX/_queue.csv example

    item,priority,series,group
    notes/chapter1.md,1,Origins,A
    notes/chapter2.md,1,Origins,A
    other.txt,5,Research,B

Smaller numbers run first, then series, group and relative filename.
Unlisted files use 100. Groups run consecutively within a priority and series.
Each file gets its own packet and receipt. Check OUTBOX/_failed for errors.
Unchanged document reviews are skipped if their outputs still verify.
Run `py -3 station.py inbox --force` to repeat them. Formal JSON jobs always
rerun. Try psr_job.json and see JOBS.md for the supported logic syntax.
Keep outputs private because packets include source text.
