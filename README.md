# HeyNerd Reel Studio

Make one clear Instagram explainer with Antigravity, a phone and a local editor. English + Roman Hinglish. No Codex subscription or MCP server required.

**[Download the interactive workbook](https://github.com/justsober/heyNERD-newdIT/raw/refs/heads/main/output/pdf/HeyNerd-Reel-Studio.pdf)** · **[Download the skill ZIP](https://github.com/justsober/heyNERD-newdIT/raw/refs/heads/main/heynerd-reel.zip)** · [Inspect the instructions](heynerd-reel/SKILL.md)

## Install in one Antigravity project

1. Download the skill ZIP. Review the instructions and optional Python scripts before use.
2. Extract the folder into your project's `.agents/skills/`. Check the path ends in `.agents/skills/heynerd-reel/SKILL.md`. Avoid an extra nested folder. Preserve any existing custom version.
3. Open that project in Antigravity. Start a new conversation and select the skill from the slash menu. The first response should ask one question. If it is missing, check the path and reopen the project. See [Google's skill guide](https://antigravity.google/docs/skills/) and [slash commands](https://antigravity.google/docs/slash-commands/).

```text
/heynerd-reel ideas Give me three everyday physics questions I can film at my desk. No edits.
/heynerd-reel script Write a 25-second Roman Hinglish reel about why fans look backwards on video.
/heynerd-reel review Inspect my selected local take. Give a timecoded cut list. No uploads.
/heynerd-reel insights Compare these two redacted results after 48 hours. Suggest one test.
```

The words after the skill name describe the task. Run one line at a time. If the menu is unavailable, open the [editorial](heynerd-reel/references/editorial.md), [production](heynerd-reel/references/production.md) or [analytics](heynerd-reel/references/insights.md) guide directly. The workflow also works manually.

## Optional local helpers

From inside the extracted skill folder, with Python 3.10+ available:

```text
python scripts/inspect_take.py "path/to/your-take.mp4"
python scripts/insights.py "path/to/your-report.csv"
```

The first needs FFmpeg and FFprobe on PATH. It inspects streams and flags quiet intervals for human review. The second uses only Python's standard library. See the [example CSV](heynerd-reel/references/insights.md). Neither script edits footage or posts anything. Transcription, if needed, uses a separate local Whisper installation.

## Save privately

Open the downloaded PDF in a form-capable reader and save a separate copy for each reel. Use the contents page, navigation links and worksheets on pages 22 to 24. Keep completed forms, analytics, chats, credentials and media outside this public repo. For an update, upload only the reviewed source folder, refreshed ZIP and blank PDF via **Add file > Upload files**. Review the diff before merging.
