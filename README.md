# yt-mp3-downloader

## ⚡ Ctrl+C. Ctrl+V. Listo. Sin Enter, sin interfaz, sin vueltas: solo tu MP3.

## ⚡ Ctrl+C. Ctrl+V. Done. No Enter, no UI, no fuss: just your MP3.

---

Paste a YouTube link into the terminal and it downloads as an MP3. You don't press Enter or anything else.

## Features

- **Paste and go.** The download starts as soon as you paste. You never press Enter.
- **Queue.** Keep pasting links while a download runs. They go into a queue and download one at a time, in order. If one paste contains several links, every link is queued.
- **320 kbps MP3.** It takes the best audio stream YouTube offers and converts it to MP3 at 320 kbps.
- **Cover art.** The video thumbnail is cropped to a square and embedded as the album cover.
- **Metadata.** The title, artist and source URL are written into the MP3 tags.
- **Supported links:** `youtube.com/watch`, `youtu.be`, `shorts`, `live`, `m.youtube.com` and `music.youtube.com`. Playlist links download only the video they point to.

## Requirements

- Windows 10 or 11
- Python 3.10 or newer
- FFmpeg

## Step-by-step setup (Windows)

### 1. Install Python

1. Download Python from <https://www.python.org/downloads/windows/>.
2. Run the installer. On the first screen, tick **"Add python.exe to PATH"**, then click **Install Now**.
3. Open a new **PowerShell** window and check the install:

   ```powershell
   python --version
   ```

### 2. Install FFmpeg

The easiest way is with `winget`, which is built into Windows 10 and 11:

```powershell
winget install Gyan.FFmpeg
```

Close PowerShell, open it again, and check the install:

```powershell
ffmpeg -version
```

> **Without winget:** download a build from <https://www.gyan.dev/ffmpeg/builds/>, extract it (for example to `C:\ffmpeg`) and add `C:\ffmpeg\bin` to your `PATH` environment variable.

### 3. Download this project

With Git:

```powershell
git clone https://github.com/Maximiliano-Toledo/yt-mp3-downloader.git
cd yt-mp3-downloader
```

Without Git, click **Code → Download ZIP** on GitHub, extract the ZIP, then open PowerShell inside the extracted folder.

### 4. Install the Python dependencies

```powershell
python -m pip install -r requirements.txt
```

> If you get a permissions error, add `--user`:
> `python -m pip install --user -r requirements.txt`

### 5. Run it

You can start it either way:

- Double-click **`mp3.bat`**, or
- From PowerShell, run:

  ```powershell
  python yt_mp3.py
  ```

## Usage

1. Copy a YouTube link.
2. Click in the terminal window and paste it with `Ctrl+V` or a right-click.
3. The download starts on its own. Paste more links whenever you like; they queue up.
4. The MP3 files are saved in the **`descargas`** folder, next to the script.
5. Press `Esc` to quit after the queued downloads finish, or `Ctrl+C` to stop right away.

The program's messages are in Spanish:

| Message | Meaning |
|---|---|
| `+ Encolado` | Link added to the queue |
| `⬇ Descargando` | Downloading |
| `✔` | Finished |
| `✘ Error` | Download failed |

## Troubleshooting

| Problem | Fix |
|---|---|
| `HTTP Error 403: Forbidden` | YouTube changed something and yt-dlp needs an update. Run `python -m pip install -U --user yt-dlp`. |
| `ffmpeg not found` / no MP3 created | FFmpeg isn't on your `PATH`. Repeat step 2 and open a new terminal. |
| `'python' is not recognized` | Python isn't on your `PATH`. Reinstall it with **"Add python.exe to PATH"** ticked. |
| Pasting does nothing | Click inside the terminal window first so it has focus, then paste. |

## How it works

The script reads keystrokes one by one using `msvcrt`, so it only runs on Windows. When no keys arrive for about 150 ms, it takes that as the end of a paste. It then searches what was pasted for YouTube links and adds them to a queue. A background worker downloads the queued links with [yt-dlp](https://github.com/yt-dlp/yt-dlp) and converts them to MP3 with FFmpeg.

## Disclaimer

This tool is for personal use only. Download content only when you have the right to, and respect YouTube's Terms of Service and copyright law.
