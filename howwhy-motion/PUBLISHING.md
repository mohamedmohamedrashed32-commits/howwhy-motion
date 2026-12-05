# Publishing this skill as a public repository

Read this when the owner asks for the skill to go on GitHub.

## What goes in the repository

```
<repo root>/
  README.md            the repo-level readme (see below)
  NOTICE.md            attribution for adapted work
  LICENSE              the owner chooses (section 3)
  howwhy-motion/       this whole folder, unchanged
```

The skill folder is self-contained: SKILL.md, references/, scripts/, assets/, examples/, templates/.

## 1 · Check before anything else

- The account it will live under, confirmed by the owner in writing.
- Public or private, confirmed. A public repo is visible to anyone with the link, indexed by search, and cannot be unpublished from other people's caches.
- Whether his name and channel should appear in the repo, or whether it should be presented as a tool without his branding.

## 2 · Repo-level README (template)

```markdown
# howwhy-motion

A production playbook for short, narration-led 9:16 explainer videos: custom vector drawing
frame by frame, Arabic typography rules, designed sound, and a critique loop that rejects
anything that is not clean. Written so an AI agent can pick it up and follow it.

- SKILL.md: 35 numbered rules, each with what / why / how to check
- references/: 14 files, from directing craft to pronunciation to verification
- scripts/: render, QA, music, SFX, reference analysis
- templates/: style bible, critique scorecard, claims ledger, pronunciation dictionary

Requires ffmpeg and python3 with numpy; playwright or Chrome for the render page.

Adapted ideas and code are credited in NOTICE.md.
```

## 3 · The licence question

**Decided 5 Dec 2026: fully open, no rights reserved in practice.** His words: he wants the repository open so any AI can use all of it and read it. MIT for the code and CC BY 4.0 for the written material give exactly that: anyone may use, modify and redistribute it, including commercially, with one condition, credit. Say this in plain words in the repository README, in one short paragraph, once.

**MIT for the code, CC BY 4.0 for the written material.** `publish/LICENSE` and `publish/LICENSE-CONTENT` implement it. He can override to all rights reserved; if he does, delete both files and add a plain "all rights reserved" notice instead.

The options it was chosen from:

1. **No licence**: all rights reserved. Anyone can read it, nobody may reuse it. Simplest, and defensible for a personal playbook.
2. **MIT for the code, CC BY 4.0 for the writing**: others can use and adapt with credit. Friendly, and normal for a public skill.
3. **MIT for everything**: maximum reuse.

Whatever he chooses, the repository must keep the attribution for the MIT-derived work it contains (reference analysis and SFX mapping from motalim-ai/motion-starter-kit, pacing numbers from published sources). That obligation survives any licence he picks.

## 4 · Upload path

The GitHub integration can read, and can open issues and pull requests, but it has **no create-repo and no file write**. So publishing is one of:

- **browser**: create the public repository in the web UI, then upload the folder through the file uploader. Sixty-plus files in a few rounds, every commit visible in his account.
- **token**: he mints a personal access token with repo scope, saves it through a vault link, and the push happens from a workspace with git. Cleaner for later updates.

Never push with a token he pasted in a chat. Never force-push. Never add a collaborator without his word.

## 5 · After publishing

- Verify the repository page loads and the file tree is complete (count the folders: references, scripts, assets, examples, templates).
- Check that the README renders and the attribution file is present.
- Report the URL and what is in it, and say plainly if anything failed to upload.
