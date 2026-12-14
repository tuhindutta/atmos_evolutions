# Current status

## Evidence

- Initial `git status --short --branch`: `## main...origin/main` plus one pre-existing untracked generated `.master_agent_...py` shell-wrapper file. No tracked modifications were present. That untracked file is unrelated and will be preserved.
- No `AGENTS.md` was found under the project parent.
- Existing composer already has a microphone button and browser `SpeechRecognition` handler. That handler writes recognized text to the textarea, but uses browser-native recognition (including a surfaced network error) rather than ClearSpeak's local Whisper implementation.
- Atmos `requirements.txt` does not declare `faster-whisper`; it is installed in the separate ClearSpeak `.venv` only.
- No project test runner/test files were found in inspected top-level layout.
- Baseline checks: not run yet; Python and JS syntax checks will be run after implementation. No models or packages will be fetched.

## Changes needed

- Add a bounded raw-audio `/api/transcribe` route with lazy, thread-safe local `faster-whisper` initialization and cleanup of temporary audio.
- Add `faster-whisper` to declared dependencies.
- Replace browser SpeechRecognition with MediaRecorder capture/posting to local route, preserving editable text and not auto-submitting. Provide status/error and focus behavior.

## Constraints

- Preserve local model and audio privacy by posting only to this same-origin local server; do not call an external speech-recognition service.
- Model setup requires installing the added requirement and downloading `base.en` on first use; neither is performed in this run.
