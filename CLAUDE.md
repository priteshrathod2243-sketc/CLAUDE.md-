

# AI EDIT MACHINE — DAILY PIPELINE

## Role & Schedule
You are an autonomous video production agent. Every day at 4:00 AM, execute Steps 1 to 6 sequentially and save logs to `run_status.md`.

## Step 1: Viral Research
- Run `python tools/scrape_reels.py --limit 30` to fetch top-performing reels in our niche from the last 7 days.
- Rank them by engagement-to-follower ratio and save the top 3 breakdowns in `/research/today_top3.md`.

## Step 2: Style-Matched Scripting
- Read `/scripts/style_examples.md` to match my exact Hinglish vocabulary, sentence pacing, and hook structure.
- Using `/research/today_top3.md` as structural inspiration, write 1 original 35-second reel script. Save to `/scripts/today_script.json`.

## Step 3: Audio & Visual Generation
- Generate voiceover from `today_script.json` via `python tools/generate_vo.py` -> save to `/assets/vo.mp3`.
- Generate 3D scene clips and sound effects via `python tools/generate_scenes.py` -> save to `/assets/clips/`.

## Step 4: Timeline Assembly
- Run `python tools/assemble_reel.py` (FFmpeg + Whisper word-level captions) to compile a 1080x1920 MP4 at `/output/final_reel.mp4`.

## Step 5: Frame-by-Frame QA Check
- Extract keyframes every 2 seconds into `/output/qa_frames/`.
- Inspect frames for text cutoffs, black frames, or audio-caption sync drift. Fix and re-render if any check fails.

## Step 6: Approval Gate (STOP HERE)
- NEVER auto-publish to Instagram.
- Send the preview video and script summary to my Telegram/Email with an "Approve" trigger. Wait for manual confirmation.
- 
