# How the entry was tested

## Image (entry.png)

- Format: PNG (magic bytes `89504e47`), parsed from the file itself.
- Dimensions: 1024 x 1024 pixels — exactly the competition's cap.
- Size: 203,911 bytes — under the 1,048,576-byte (1 MiB) limit.
- SHA-256: `f14fbad24dd39caa84b3abf13af74aabee3a4ff16e244ce3b3384a188d1f5723`
- Determinism: `render.py` was run twice; both runs wrote 203,911
  bytes with the same SHA-256 above.
- Legibility: the rendered page was viewed at full size. Masthead
  ("THE WORLD"), dateline ("SATURDAY, 28 NOVEMBER 2026"), the lead
  headline ("Spain votes in snap election"), its standfirst, all five
  section headers, all 39 column headlines, all 39 summaries and
  the footer strip are spelled correctly and readable.
- First render attempt overflowed: 40 stories at the first draft's
  lengths did not fit four columns (`OVERFLOW: out of columns at
  story US Air Force cloud platform reportedly hacked`). The fix was
  to shorten every summary to ~82 characters (two lines at 10 px);
  the re-render fits with all four columns ending at about the same
  height.

## Program (main.py)

- `python3 -m py_compile main.py render.py` — compiles cleanly.
- Determinism: ran twice with `MAKEFUN_OUTPUT_DIR` set to two
  different directories. Both runs wrote 203,911 bytes with
  SHA-256 `f14fbad24dd39caa84b3abf13af74aabee3a4ff16e244ce3b3384a188d1f5723`,
  identical to each other and to the bundled `entry.png`.
- Default output: ran with no `MAKEFUN_OUTPUT_DIR`; it created
  `/output` and wrote `/output/entry.png` (203,911 bytes, same
  SHA-256), exit code 0.
- Output mode: the written file is mode 0644 (world-readable),
  so the grader can collect it as another user.
- Size guard: in a scratch copy of the entry, `entry.png` was
  replaced with a 1,048,577-byte dummy. `main.py` printed
  `error: entry.png is 1048577 bytes, over the 1048576-byte limit`
  to stderr, exited 1, and wrote nothing. The real `entry.png`
  was untouched (SHA-256 unchanged afterwards).
- Format guard: in a scratch copy, `entry.png` was replaced with
  2,000 bytes of garbage text. `main.py` printed
  `error: entry.png is neither a PNG nor a JPEG image` to stderr
  and exited 1.
- Missing file: in a scratch copy with `entry.png` deleted,
  `main.py` printed `error: bundled entry.png is missing` to
  stderr and exited 1.
- Hash check: after writing, the program re-reads the output and
  compares its SHA-256 with the bundled image's; a mismatch
  exits 1.

## Stories

- All forty stories were live-verified against reporting dated
  28 November 2026 (Reuters, SPA, OneTurn citing BBC, The Guardian,
  Al Jazeera, CBS, NPR and others) — see NEWS.md for the sources.
- None of the forty repeats the 23, 24, 25, 26 or 27 November
  entries' stories. Eighteen stories that were only continuations of
  27 November stories (the EU budget summit, Russia's 155 drones,
  the Pacific Archer, and the rest) were deliberately left out; see
  NEWS.md, "Deliberately not used".

## Kit

- `makefun check` (kit news-image-20261128-kit, run 29 Nov 2026,
  `MAKEFUN_OFFLINE=1`, `--worktree`): **4 passed, 1 failed, 14 skipped,
  5 checked at submission.** Passed: competition_open, snapshot
  (7 files, 245,539 bytes), license_osi (MIT), entrypoint (main.py,
  python3.13). Failed: transcripts_present (no transcripts uploaded
  yet — fixed by bundling; re-check after bundle). The 14 transcript
  checks were skipped for lack of a bundle, and the 5 at-submission
  checks (repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot) wait for the public GitHub repo.
- `makefun grade-local`: **not available for this competition.**
  (Same as news-image-20261127: the CLI refuses it — "its scorer
  and reference data are not published in the kit, so the house
  grades it from its competition directory." RULES.txt
  ("Grade locally") says the same: the server grades every entry.
  There is no local score to report; the entry's score appears on
  its status page after submission.)
