# Advance Academy Video Studio

This is where your Reels are edited. You record a video in English, and Claude (an AI assistant) edits it into a 9:16 Reel with:
- Vietnamese subtitles
- a big headline at the start
- highlighted key points
- your name card
- a "COMMENT …" card

**Latest video:** Business Analyst, version 5. It has your round-1 feedback applied. Section A, step 3 shows where to find it.

There are two ways to use this. Pick the one you need:

- **A. Just watch the videos and give feedback.** Nothing to install, about 10 minutes the first time.
- **B. Edit videos yourself on your own computer.** About 30 minutes, one time only.

---

## A. Watch the videos and give feedback

### Step 1. Create a GitHub account (one time only)
GitHub is the website where the project is stored.
1. Go to **https://github.com/signup**.
2. Enter your email, choose a password and a username, and follow the steps. GitHub emails you a code to type in.
3. Send your **GitHub username** to the editor. They will invite you to the project.

### Step 2. Accept the invitation (one time only)
1. Open your email and find the message from GitHub: *"…invited you to collaborate on advance-academy-studio"*.
2. Click **View invitation**, then the green **Accept invitation** button.

The project is private. Only invited people can see it.

### Step 3. Find the latest video
1. Go to **https://github.com/CheriboWest/advance-academy-studio** and sign in if asked.
2. Click the **videos** folder.
3. Click the folder of the video. Folders are named *date_topic*, for example **2026-11-30_BA**.
4. Click **output**. The highest version number (`v05`, `v06`, …) is the newest video.
   - `…_VI_Final_v05.mp4`: the video
   - `editing_summary.md`: what was changed, and **questions for you**

### Step 4. Download and watch the video
1. Click the video file, for example `AA_BusinessAnalyst_5Skills_VI_Final_v05.mp4`.
2. The video is too big to play on GitHub. Click the **download button** (the ⤓ arrow icon at the top right of the file, or **View raw**).
3. The file goes to your **Downloads** folder. Double-click it to play.
   - Mac: it opens in QuickTime.
   - Windows: it opens in Films & TV / Media Player.

To check it on your phone, send the file to yourself (AirDrop, Zalo, email…). The 9:16 format looks best on a phone.

### Step 5. Read the summary and answer the questions
1. Go back to the **output** folder (step 3) and click **editing_summary.md**. It opens as a normal page you can read.
2. The **"Please check / approve"** section lists questions only you can answer, such as facts or claims you said in the video. Reply to the editor.

**Open questions for the Business Analyst video:**
1. The software hears *"learn business analytics role"*. We think you said **"land a business analyst role"**, meaning "get a BA job". Correct?
2. *"I've had international students land business analyst roles in the UK within two months."* Is this accurate?
3. The ending card says **COMMENT "BA"**, with *"Nhận framework làm mini-project thực tế"*. OK?

### Step 6. Send feedback
Message the editor (Zalo, email, anything), with **times** like you did before:

> 0:01 – add a big headline "Business Analyst Jobs in UK"
> 0:16 – make the 5 skills stand out
> 0:39 – ending is too sudden, make it 2 seconds longer

- **Feedback about one video** is fixed in a new version, for example `v06`. Old versions are kept.
- **Feedback for all videos** (for example "text bigger") is saved as a permanent rule, so you never have to say it again.

**Rules saved from your round-1 feedback:**
- A big headline at the start of every video.
- Listed points (for example "5 core skills") shown as highlighted cards, one at a time.
- Bigger text everywhere.
- No sudden ending. The sign-off stays, plus about 2 seconds.

---

## B. Edit videos yourself on your computer

You only do the setup (B1–B4) once. After that, every video is section B5.

### B1. Install the Claude app
1. Go to **https://claude.ai/download** and download the app for your computer (Mac or Windows).
2. Install it like any app:
   - Mac: drag it to Applications.
   - Windows: run the installer.
3. Open it and sign in with your Claude account.
   - The editing feature, called **Claude Code**, needs a paid Claude plan (Pro or higher).

### B2. Install GitHub Desktop (to download the project)
1. Go to **https://desktop.github.com** and download GitHub Desktop.
2. Install it, open it, and **sign in with your GitHub account** (the one from step A1).

### B3. Download the project to your computer
1. In GitHub Desktop, click **File → Clone repository…**
2. In the list, click **CheriboWest/advance-academy-studio**.
3. Under **Local path**, choose where to keep it, for example your **Documents** folder.
4. Click **Clone**.
5. Wait for it to finish. It downloads about 100 MB.

You now have a folder **advance-academy-studio** inside Documents.

### B4. Let Claude set up the computer
1. Open the **Claude** app and click the **Code** tab.
2. When it asks for a folder, choose **Documents → advance-academy-studio**.
3. Type this message and press Enter:

   > Set up this project on my computer so I can edit videos. Follow the setup section in README.md.

4. Claude will install a few free tools: ffmpeg for video, plus the speech-to-text engine. It **asks your permission** before each step. Click **Allow** or **Yes**.
5. When it says setup is done, you are ready. This takes about 5–10 minutes.

### B5. Edit a new video (every time)
1. Record your video as usual and copy it to your computer. Remember where it is, for example Downloads.
2. Open the **Claude** app → **Code** tab, in the **advance-academy-studio** folder.
3. Type a message like this, changing the details:

   > New video: the file is in Downloads, called **visa.mp4**.
   > Headline: **Visa Sponsorship Explained**.
   > CTA keyword: **SPONSOR**. Category: Immigration.
   > Please edit it with /edit-video.

4. Claude creates the video's folder, edits the video and checks it. This takes about 2–5 minutes.
5. When it finishes, Claude tells you where the video is. To open the folder: **Documents → advance-academy-studio → videos → (your video) → output**.
6. Watch it. For changes, just type them in Claude with times, for example *"0:12 the subtitle is wrong, it should say…"*.

### B6. Save your work to GitHub (so the editor sees it)
Type in Claude:

> Commit and push the finished video to GitHub.

Or do it yourself in GitHub Desktop:
1. Write a short summary at the bottom left, for example "Visa video v01".
2. Click **Commit to main**.
3. Click **Push origin** at the top.

**Your original recordings never leave your computer.** Only the finished video, subtitles and summary go to GitHub.

### B7. Get the editor's latest changes
Before editing, open GitHub Desktop and click **Fetch origin**, then **Pull origin** if it shows up. Your copy then has the newest rules and fixes.

---

## What it does and doesn't do

**Does:**
- Cuts pauses, mistakes and repeated sentences, and starts on the strongest line.
- Makes the video vertical 9:16, with gentle zooms to hide the cuts.
- Cleans the sound and sets a standard volume.
- Adds the subtitles and graphics listed at the top, plus a quality check.

**Not yet:**
- **Your logo.** Please send the logo file (PNG, ideally with a transparent background) to the editor.
- Background music, B-roll and fancy animations.

**Never:**
- Changes what you said.
- Invents facts.
- Posts anything online.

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
