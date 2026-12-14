# Current status

## Evidence

- Initial `git status --short --branch`: `## main...origin/main` plus pre-existing untracked `.master_agent_8082api.205218.4d7ae770c6314ccda251b95612b0519f.6pg5mx_g.py`; preserve it.
- No pre-existing changes in the intended UI files.
- Existing button markup and `setChatBusy`/click handler currently write `Stop`, `Stopping…`, and `Finishing…` text into the control.
- CSS currently pads the control for text, so it is wider than adjacent composer icon buttons.
- No discovered test or package configuration dedicated to the UI.
- Baseline files copied under `baseline/web/` before edits.

## Changes needed

Remove visible text from all stop-button states; keep the stop glyph while communicating state through accessible name/title; style it to match adjacent icon button dimensions.

## Constraints

No dependency changes. Preserve stop behavior and all unrelated files. Browser-level visual verification is unavailable unless a suitable local browser test is discovered.
