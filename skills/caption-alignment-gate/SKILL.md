# Caption Alignment Gate: Word Timings, Readable Arabic Captions

Turn speech into captions that land on the spoken word and stay readable, instead of trusting sentence level timestamps that can drift by seconds.

Source method studied 2026-12-28: WhisperX, BSD-2-Clause, 27224 stars at check, https://github.com/m-bain/whisperX. Rewritten in our own words, nothing installed, no upstream text or code copied.

## Method
1. Voice activity first. Cut silence before transcription so the recognizer does not invent words over quiet stretches, and keep a map back to the original timeline.
2. Transcribe for text, not for timing. Treat utterance timestamps as rough placement only. Word timing comes from a separate forced alignment pass that matches the transcript sounds against the audio.
3. Check the alignment model for the language before promising word timings. Default alignment models cover a few European languages. Arabic needs a suitable alignment model chosen and tested on a short sample first, with coverage measured, not assumed.
4. Count coverage. Report what share of words got a real aligned start and end. Numbers, currency, and symbols outside the alignment dictionary often get no timing. Interpolate those between neighbours and flag them as estimated, never present them as measured.
5. Chunk words into caption cards by reading, not by sentence. One to two short lines, break at phrase boundaries, cap characters per second so a viewer can finish reading, keep a minimum on screen time, and never let cards overlap or run past the next spoken word.
6. Arabic rendering is its own gate. Real font, right to left order checked in a rendered frame, numbers and Latin terms placed deliberately, diacritics kept only where they change meaning. A correct timing file with broken letter order is still broken.
7. Spot check by ear. Play three places, start, middle, end, and confirm the card changes on the word. Drift that grows over the clip means the timeline map is wrong, not the captions.
8. Speaker labels are optional and separate. Diarization needs its own model and consent for recording people, and overlapping speech stays a known weak spot. Never let speaker guessing block caption timing.

## Where it applies for us
Reels Studio client reels and clipping captions, قصص وعبر narration sync when the project resumes, مركز القدس and Nissan Expert spoken posts, meeting and interview transcripts where who said what matters.

## Guardrails
- Nothing installed and no model downloaded without Ahmed approval. Heavy GPU stacks and gated model tokens are a decision, not a default.
- Client audio and recordings stay local. No uploading speech to a free transcription service to save time.
- Estimated timings are labelled estimated in the working file. Coverage below the agreed bar means manual timing or a different alignment model, said plainly.

## Done when
Coverage is reported, every card passes reading speed, line, overlap, and duration checks, Arabic order is verified in a frame, and three spot checks land on the spoken word.
