# Local edit room

## Shoot

Plan a short test first. Record a quiet voice sample and room tone. Lock focus where appropriate, keep the mic distance consistent, and record alternate first lines with a small gap around each. Film a clean proof shot and a static plate for labels. Use a diagram for a moving machine. Avoid touching machinery. Keep private screens out of the shot.

## Inspect

Use FFprobe for duration, audio streams, frame rate, rotation and dimensions. The optional helper needs Python 3.10+, ffmpeg and ffprobe on PATH. Run it from the installed skill folder, substituting the real source path.

    python scripts/inspect_take.py "D:/Footage/take 1.mp4"

It reads the first audio track and writes JSON to the terminal. Quiet intervals are candidates. Music can hide a pause and soft speech can trigger a false positive. Check the actual sound and nearby frames. If the tool cannot hear or see a track, mark that limitation.

Sample frames into a fresh working directory only, for example with ffmpeg -n -i INPUT -vf fps=1/3,scale=360:-2 WORK/frame-%04d.jpg. Use the actual timebase for cuts. Inspect densely around transitions. Transcribe speech locally with Whisper if installed, using a multilingual model for code switching. Check names, numbers, slang and timing against playback. If unavailable, request a local transcript or draft untimed caption text, clearly labelled. Never fabricate speech timings.

## Cut list and preview

Return take | source in-out | action | reason | output in-out | confidence. Map source times to the shortened timeline. Preserve important breaths, setups and punchline pauses. Remove repeated takes only after choosing the best complete sentence. For example, keeping 00:02-00:06 then 00:08-00:11 produces output 00:00-00:04 then 00:04-00:07. Re-time the captions on the edited audio.

In a local editor, duplicate the sequence. Set a vertical canvas, place voice first, trim, add proof shots, then add captions and sound. Choose crop or padding shot by shot. Keep essential labels away from interface controls. For screen recordings zoom into the tap target while preserving context. Use two short subtitle lines at most and break on speech phrases. Duck music under speech. Check on a phone speaker, on mute and with headphones.

An available FilmCraft MCP may offer inspection, import or preview. Check live tools and project identity first. Request only needed operations. Otherwise give equivalent manual steps for Shotcut or the creator's editor. HyperFrames or Three.js can help illustrate one specific beat when available. Do not assume they can operate a timeline.

## Deliver

After preview approval export to a new basename, for example fan-v02.mp4, targeting 1080 x 1920, H.264, yuv420p, AAC if audio, with appropriate source cadence. Inspect with ffprobe and decode the entire file using ffmpeg -v error -xerror -i OUTPUT -f null -. Check first, middle and last frames, sync and caption edges. Note any unverified checks.

Supply a matching fan-v02.md with title, cover words, caption, relevant hashtags, source URLs, media credits and one proposed test. Keep drafts and optional SRT in the working folder. Do not auto-publish.
