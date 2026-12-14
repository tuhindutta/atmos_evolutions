Request: Polish the chat interface so detailed agent activity is collapsed by default while progress updates appear in a separate, expanded-by-default area.
Evolution type: capability/UI presentation.
Scope: web/app.js and web/styles.css; web/index.html only if the existing message layout requires it.
Acceptance: (1) activity trace remains available but is collapsed by default; (2) progress reports are visually separate and expanded by default; (3) streaming and restored history render consistently; (4) existing chat behaviors remain intact.
Verification: inspect relevant frontend flow, run available syntax/build/tests, and review the scoped diff.
Constraints: preserve pre-existing untracked runtime file; no dependency/network changes.
