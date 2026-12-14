# Objective

Integrate the existing ClearSpeak local Whisper transcription capability into Atmos's chat composer.

- **Evolution type:** Capability and UI integration.
- **Scope:** Replace the current browser `SpeechRecognition` path with mic capture in the Atmos chat composer, transcription through a local FastAPI endpoint using `faster-whisper`, and insertion of the resulting English text into the message textarea. The user must be able to edit the transcription or press Enter to submit it; transcription must never submit automatically.
- **Acceptance criteria:**
  1. The chat composer microphone starts/stops audio capture and provides accessible state/status feedback.
  2. Stopping a recording sends it only to the local Atmos server, transcribes English with the `base.en` Whisper model, and places text into the editable composer without sending it to chat.
  3. Existing text is preserved/appended, text sizing is updated, and Enter continues through the normal chat submit path.
  4. Backend rejects empty/oversized input, uses a bounded temporary recording file, and removes it after success/failure.
  5. Focused backend/frontend syntax checks pass; no package installation or model download is performed during verification.
- **Verification:** Python syntax check, JavaScript syntax check, and a focused mocked endpoint integration check (including payload errors and successful transcription). Review scoped diffs and final Git status.
- **Constraints:** Do not expose or modify `.env`, do not install packages/download models, do not alter the separate ClearSpeak project, and preserve the pre-existing untracked generated shell wrapper.
