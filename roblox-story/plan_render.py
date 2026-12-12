#!/usr/bin/env python3
"""Plan one weekly render: pick the story, make the voice, count the frames.

Story choice: an explicit --story id wins. Otherwise the weekday picks the
story (Mon/Wed/Fri -> stories 0/1/2) rotated by week-of-year, so the same
weekday changes story after a few weeks and older stories come back round.

Outputs (one KEY=value per line, for GitHub Actions $GITHUB_OUTPUT):
  story_id, frames_voice, frames_render, duration
frames_render is capped to 90 in --test-mode (proof run, 3 seconds).
"""
import argparse, datetime, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def pick(stories, story_id):
    if story_id:
        for s in stories:
            if s["id"] == story_id:
                return s
        raise SystemExit(f"unknown story id: {story_id}")
    today = datetime.date.today()
    weekday_slot = {0: 0, 2: 1, 4: 2}.get(today.weekday(), today.weekday() % len(stories))
    idx = (weekday_slot + today.isocalendar().week) % len(stories)
    return stories[idx]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--story", default="")
    ap.add_argument("--test-mode", default="false")
    a = ap.parse_args()
    stories = json.load(open(os.path.join(HERE, "stories.json")))["stories"]
    story = pick(stories, a.story)
    out_dir = os.path.join(HERE, "out"); os.makedirs(out_dir, exist_ok=True)
    voice = os.path.join(out_dir, "voice.mp3")
    subprocess.run([sys.executable, "-m", "edge_tts", "--voice", "en-US-GuyNeural",
                    "--rate=+8%", "--text", story["voice_text"], "--write-media", voice],
                   check=True, timeout=300)
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                            "-of", "json", voice], check=True, capture_output=True, text=True)
    duration = float(json.loads(probe.stdout)["format"]["duration"])
    frames_voice = max(150, min(1800, round(duration * 30)))
    frames_render = 90 if str(a.test_mode).lower() == "true" else frames_voice
    print(f"story_id={story['id']}")
    print(f"frames_voice={frames_voice}")
    print(f"frames_render={frames_render}")
    print(f"duration={duration:.2f}")

if __name__ == "__main__":
    main()
