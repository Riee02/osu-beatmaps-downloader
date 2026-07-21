# osu! Beatmap Downloader (osu.direct)

A simple, GUI-free tool to download osu! beatmapsets directly by their **beatmapset ID**, using the [osu.direct](https://osu.direct) mirror API.

> Note [!NOTE]
> **You can use it if bancho server to slow or if you want**

---

## Features

- Download one or multiple beatmapsets in a single run
- Simple `.bat` launcher — no command line typing needed
- Automatically saves `.osz` files into a `beatmaps_downloaded/` folder
- Shows download progress in the terminal
- Works entirely offline once Python is installed (no extra dependencies)

---

## Files

| File | Description |
|---|---|
| `beatmapsapi.bat` | Launcher — double-click this to run the tool |
| `BeatmapsApi.py` | Python script that handles the actual downloading |

> [!NOTE]
> **Both files must be kept in the **same folder**. You can place that folder anywhere (Desktop, USB drive, etc.) — it will still work.**

---

## Requirements

- **Python 3** installed, with `python` added to your system PATH.
  Check by opening Command Prompt and running:
  ```
  python --version
  ```
  If a version number is printed, you're good to go.

---

## How to Use

### 1. Find the Beatmapset ID

Open the beatmap page on the osu! website. The **beatmapset ID** is the number in the URL right after `/beatmapsets/`.


### 2. Run the downloader

Double-click `beatmapsapi.bat`. A terminal window will open and ask for the beatmap ID.


### 3. Done

The `.osz` file(s) will be downloaded into a `beatmaps_downloaded/` folder created next to the script. You can then open them directly with osu! to install the beatmap.

---

## Notes

- This tool downloads through the osu.direct mirror API: `https://osu.direct/api/d/{beatmapset_id}`
- If a download fails, double-check that the ID is correct and that you have an internet connection.
- After each download, the tool will ask if you want to download another beatmap (`y`/`n`).
