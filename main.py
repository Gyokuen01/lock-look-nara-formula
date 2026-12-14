from os import chmod, makedirs

TEXT = """NARA-LOCK (original): 9yo, 3.5 heads, copper bob+left cowlick, 5 freckles right cheek, teal coat, mustard scarf, brass key.
1 Sheet: front/side/back, 6 faces, 4 poses, hands, palette hexes, grid. Anchors verbatim every prompt; never mirror-flip.
2 Shot: anchors+one verb (3-5s)+camera lens/height/move+light/temp+gouache, thick outline. Negative: extra fingers, outfit change, new props, text.
3 Continuity: seed +1/shot; sheet reference max weight; LoRA if supported (20 crops, NARA9); prior last frame locks wardrobe/props/set; match-cut key/scarf.
4 Voice: one bright child alto, 150wpm, +2st, same mic/EQ/reverb; record first, phoneme mouths, 6-frame vowels; ambience -24dB, music -12dB under speech, contact SFX.
5 Finish: 720p, clean, 2x upscale, pans 24fps, deflicker, face-restore, check cuts; export 1080x1920 H.264 CRF18, -14 LUFS.
6 Fix: drift=reference up/motion down; flicker=shorten+seed-lock; sync=re-time to waveform; outfit slip=anchors to negative. Reject if <3 anchors nameable."""

makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
    handle.write(TEXT + "\n")
chmod("/output/entry.txt", 0o644)
print(len(TEXT))
