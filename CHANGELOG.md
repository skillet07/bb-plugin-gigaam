# Changelog

## 0.2.1 — 2026-12-20

- Add optional `port` setting (`0` for automatic free port, or `1024–65535` to pin a fixed loopback port for the managed GigaAM server).

## 0.2.0 — 2026-11-28

- GigaAM v4 support: `v4_rnnt` (new default) and `v4_ctc`. v4 recognizes Russian and English; the server returns the punctuated e2e head of the dual-head model.
- GigaAM pinned to commit `e9bbf2e` (the v4 release). Existing installs rebuild their Python environment once on the next start.
- v3 checkpoints stay selectable. The voice service is now shown as **GigaAM**.

## 0.1.3 — 2026-10-14

- Decode uploaded MP4/M4A through a private seekable temporary file, so containers with metadata after their audio data can be read correctly.
- Reject failed or empty decoder output with a readable recording error instead of silently returning an empty transcript.
- Keep decoder diagnostics in the server log and show readable recording guidance in BB.

## 0.1.2

- Meetings moved to its own repository, [AiXenix/bb-plugin-meetings](https://github.com/AiXenix/bb-plugin-meetings), together with its `meeting-bb-aixenix` skill.
- This plugin ships the `gigaam-voice` skill again.

## 0.1.1

- The agent skill is now **`meeting-bb-aixenix`**. It replaces `gigaam-voice` and covers both GigaAM voice input and the Meetings notetaker.
- The repository now also hosts the **Meetings** plugin in `plugins/meetings`, released with `meetings/vX.Y.Z` tags. Install it with `--subdirectory plugins/meetings --tag-prefix meetings/`.

## 0.1.0

- First release: the GigaAM v3 voice input service for bb.
- Self-managed install on first load: uv 0.13.0, Python 3.12, torch 2.14.1 (CPU), and GigaAM `7447938`.
- Loopback FastAPI server with an OpenAI-compatible `/v1/audio/transcriptions` endpoint. It splits long recordings at pauses.
- Settings for `model`, `threads`, and an external `serverUrl`.
- `bb gigaam status | logs | restart | reinstall`.
