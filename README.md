# Advance Academy Video Studio

You record a talking video in English. Claude (an AI assistant) edits it for you into a ready-to-post 9:16 Reel. You talk to Claude in plain words; there's no editing software to learn.

Each finished Reel has:
- Vietnamese subtitles
- a big headline at the start
- highlighted key points
- your name card
- a "COMMENT …" card at the end

**The routine, once set up:**
1. Drop the video in the **inbox** folder.
2. Tell Claude the headline and CTA.
3. About 3 minutes later the edited video is ready.

**How this guide is organised:**
- **Part 1:** one-time setup, about 30 minutes.
- **Part 2:** make a video. Repeat this for every video.
- **Part 3:** ask for changes.
- **Part 4:** save and share.
- **Cheat sheet** and **If something goes wrong**: at the bottom.

---

## Part 1. One-time setup

You need:
- a computer (Mac or Windows)
- a paid Claude plan (**Pro or higher**)
- about 30 minutes

### 1.1 Create a GitHub account
GitHub is where the project is stored online, so the editor and you share the same files.
1. Go to **https://github.com/signup**. Enter your email, choose a password and a username, and follow the steps. GitHub emails you a code to type in.
2. Send your **GitHub username** to the editor.
3. You'll get an email *"…invited you to collaborate on advance-academy-studio"*. Click **View invitation**, then **Accept invitation**.

### 1.2 Install GitHub Desktop and download the project
1. Go to **https://desktop.github.com**, download it and install it.
2. Open GitHub Desktop and **sign in** with your GitHub account.
3. Click **File → Clone repository…**
4. Click **CheriboWest/advance-academy-studio** in the list.
5. Under **Local path**, choose **Documents**.
6. Click **Clone** and wait for it to finish.

You now have the folder **Documents → advance-academy-studio**.

### 1.3 Install the Claude app
1. Go to **https://claude.ai/download**, download the app for your computer and install it.
   - Mac: drag it into Applications.
   - Windows: run the installer.
2. Open **Claude** and sign in.

### 1.4 Open the project in Claude
1. In the Claude app, click the **Code** tab at the top.
2. Choose the project folder: **Documents → advance-academy-studio**.
   - Click the folder picker and select it.
   - Claude remembers it, so next time you just pick it from the list.

### 1.5 Let Claude set everything up
In the message box at the bottom, type this and press **Enter**:

> Set up this project on my computer so I can edit videos. Follow the Setup section at the end of README.md.

Claude installs a few free tools for video and speech recognition. This takes about 5–10 minutes.

**Permission questions:** Claude stops and asks before it installs or changes anything. Read the short description, then click **Allow** or **Yes**. Click **Deny** if something looks unrelated to this project.

When Claude says setup is finished, you're ready.

---

## Part 2. Make a video (every time)

### 2.1 Put the video into the inbox
1. Copy the video from your phone to the computer (AirDrop, cable, Google Drive…).
2. Open **Documents → advance-academy-studio → inbox**:
   - Mac: in **Finder**.
   - Windows: in **File Explorer**.
3. **Drag the video file into the `inbox` folder.**

Use one video per edit. You can leave several in the inbox and do them one after another.

### 2.2 Tell Claude what to make
1. Open the **Claude** app, then the **Code** tab.
2. Start a **new session** for each video. This keeps each video's conversation separate.
3. Make sure the folder is **advance-academy-studio**.
4. Copy this message, change the parts in **bold**, and press **Enter**:

> Edit the new video in the inbox with /edit-video.
> Headline: **Visa Sponsorship Explained**
> CTA keyword: **SPONSOR**
> Category: **Immigration**
> Notes: **(anything special, or leave empty)**

**Tips:**
- **Headline:** the big text at the start, at most 2 short lines, in English.
- **CTA keyword:** the word you ask viewers to comment, for example BA, SPONSOR, CV. If you didn't say a CTA, write *none*.
- **Script:** you can also paste your script under the message. It helps Claude get names and terms right.
- **Dragging the file:** instead of using the inbox, you can drag the video file straight into the Claude message box. If Claude can't read it that way, use the inbox.

### 2.3 Wait and answer questions
- Claude works for about **3–5 minutes**. It writes short updates as it goes: listening to the audio, choosing the cuts, translating, rendering, checking.
- It may ask you something, for example *"Did you say 'land' or 'learn' here?"*. Just answer in the chat.
- Keep the Claude app open until it says it's done. You can use other apps meanwhile.

### 2.4 Watch the result
When Claude finishes, it tells you the video's name and what it changed.

1. Type **open the output folder**, or open it yourself: **Documents → advance-academy-studio → videos → (date_topic) → output**.
2. Double-click the `…_VI_Final_v01.mp4` file to watch it.
3. To see it as viewers will, send the video to your phone (AirDrop, Zalo, email).

**What's in the output folder:**

| File | What it is |
|---|---|
| `…_VI_Final_v01.mp4` | The edited Reel, ready to post. |
| `…_VI_Subtitles.srt` | The subtitles as a separate file, in case a platform wants one. |
| `…_EN_Transcript.txt` | The English text of the final video, useful for the caption. |
| `editing_summary.md` | What Claude changed, plus questions for you. |

---

## Part 3. Ask for changes

Type changes in the same chat, with times, like this:

> 0:05 the subtitle should say "Graduate Visa", not "graduate visa"
> 0:20 cut the sentence about salaries
> make the ending 1 second longer

Claude makes a new version (`v02`, `v03`, …). Old versions are kept, so you can always compare.

**If a change should apply to all future videos too, say so:**

> From now on, always put the headline in yellow.

Claude saves it as a permanent rule, so you never have to repeat it.

**Already saved from your first feedback:**
- A big headline at the start.
- Listed points shown as highlighted cards.
- Bigger text.
- No sudden ending: about 2 seconds after the sign-off.

---

## Part 4. Save and share

When you're happy with a video, just tell Claude **"OK, approved"**. Claude saves it to GitHub automatically: the finished video, subtitles and summary. The editor sees it at **https://github.com/CheriboWest/advance-academy-studio**.

The first few times, Claude may ask permission to upload (`git push`). Click **Allow**. To stop being asked, see "Stop the upload question" below.

**Your original recording never leaves your computer.** Only the finished files are uploaded.

**Before you start a new video**, get the latest rules and fixes from the editor:
1. Open **GitHub Desktop**.
2. Click **Fetch origin**.
3. If **Pull origin** appears, click it.

Or tell Claude: **"Get the latest changes from GitHub."**

**Stop the upload question (optional, one time).** Open the file `.claude/settings.local.json` in the project folder with TextEdit (Mac) or Notepad (Windows). If the file doesn't exist, ask Claude to create it, then check it yourself. Make it look like this, and save:

```json
{ "permissions": { "allow": ["Bash(git push origin main)", "Bash(git push)"] } }
```

---

## Cheat sheet: messages you can copy

| You want to… | Type this |
|---|---|
| Edit a new video | `Edit the new video in the inbox with /edit-video. Headline: … CTA keyword: …` |
| See the result | `Open the output folder.` |
| Change something | `0:12 …` (time + what to change) |
| Make it a rule for all videos | `From now on, always …` |
| Get the version without subtitles | `Make a clean version without subtitles.` |
| Approve and save to GitHub | `OK, approved.` |
| Get the editor's updates | `Get the latest changes from GitHub.` |
| See all videos and their status | `Show me videos.csv as a table.` |

---

## If something goes wrong

- **Claude says a tool is missing** (ffmpeg, Python…): type *"Please install what's missing, following the Setup section in README.md"*.
- **Claude asks something you don't understand:** type *"Explain that in simple words. What do you recommend?"*.
- **The video looks wrong** (subtitles cut off, a graphic over your face…): describe it with the time, the same as a change in Part 3.
- **"Permission denied" or Claude seems stuck:** close the session, start a new one in the same folder, and type *"Continue editing the video in videos/(folder name)"*.
- **Still stuck:** send the editor a screenshot of the Claude window.

**Claude never:**
- changes what you said
- invents facts
- deletes your original recording
- posts anything online

---

## What it can't do yet

- **Your logo.** Please send the logo file (PNG, ideally with a transparent background) to the editor.
- Background music, B-roll and fancy animations.

---

## Setup (technical, for Claude or the editor)

Needs Python 3.10+, ffmpeg built with libass, and git.

| OS | Install ffmpeg |
|---|---|
| Mac | Install Homebrew, then `brew install ffmpeg` |
| Windows | `winget install Gyan.FFmpeg` |
| Linux | Use the package manager |

Then, in the project folder:

```bash
python3 -m venv .venv && .venv/bin/pip install faster-whisper
```

On Windows the path is `.venv\Scripts\pip`. The speech model (small.en, about 480 MB) downloads on first use.

Check the setup:
1. Run `python3 tools/test_render.py`. It should print `ok`.
2. Run `ffmpeg -filters | grep -E " ass "`. It should show the `ass` filter.

**More details:**
- Full rules: [`CLAUDE.md`](CLAUDE.md)
- Style and editorial bible: [`docs/master-instructions.md`](docs/master-instructions.md)
- Pipeline steps: [`.claude/skills/edit-video/SKILL.md`](.claude/skills/edit-video/SKILL.md)
