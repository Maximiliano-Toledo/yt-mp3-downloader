"""Pegá links de YouTube en la terminal y se descargan como MP3 al instante (sin Enter).
Podés seguir pegando mientras descarga: se encolan y bajan en orden.

Uso: python yt_mp3.py   (Ctrl+C o Esc para salir)
"""
import msvcrt
import os
import queue
import re
import sys
import threading
import time

import yt_dlp

sys.stdout.reconfigure(errors="replace")

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "descargas")
YT_RE = re.compile(
    r"(?:https?://)?(?:www\.|m\.|music\.)?(?:youtube\.com/(?:watch\?\S*?v=|shorts/|live/)|youtu\.be/)[\w-]{11}(?:(?!https?://|(?:www\.|m\.|music\.)?youtu)\S)*"
)
IDLE = 0.15  # segundos sin teclas = terminó el pegado

jobs: "queue.Queue[str]" = queue.Queue()
print_lock = threading.Lock()


def log(msg: str) -> None:
    with print_lock:
        print(msg, flush=True)


def download(url: str) -> None:
    opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(OUT_DIR, "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "noprogress": True,
        "writethumbnail": True,
        "postprocessors": [
            {"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "320"},
            {"key": "FFmpegThumbnailsConvertor", "format": "jpg", "when": "before_dl"},
            {"key": "FFmpegMetadata"},
            {"key": "EmbedThumbnail"},
        ],
        # recorta la miniatura al centro en cuadrado (formato portada de disco)
        "postprocessor_args": {
            "thumbnailsconvertor+ffmpeg_o": [
                "-c:v", "mjpeg", "-qmin", "1", "-qscale:v", "1",
                "-vf", "crop='min(iw,ih)':'min(iw,ih)'",
            ],
        },
    }
    log(f"⬇  Descargando: {url}")
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=True)
        log(f"✔  {info.get('title')}  (en cola: {jobs.qsize()})")
    except Exception as e:
        log(f"✘  Error con {url}: {e}")


def worker() -> None:
    while True:
        url = jobs.get()
        try:
            download(url)
        finally:
            jobs.task_done()


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    threading.Thread(target=worker, daemon=True).start()
    log(f"Pegá links de YouTube (Ctrl+V / click derecho). Esc para salir.\nCarpeta: {OUT_DIR}\n")
    buf, last = "", 0.0
    while True:
        if msvcrt.kbhit():
            ch = msvcrt.getwch()
            if ch == "\x1b":
                break
            if ch == "\x03":
                raise KeyboardInterrupt
            if ch in ("\x00", "\xe0"):  # teclas especiales (flechas, etc.)
                msvcrt.getwch()
                continue
            buf = buf[:-1] if ch == "\x08" else buf + ch
            last = time.time()
            continue
        if buf and time.time() - last > IDLE:
            urls = YT_RE.findall(buf.replace("\r", " ").replace("\n", " "))
            for url in urls:
                if not url.startswith("http"):
                    url = "https://" + url
                pending = jobs.qsize() + (0 if jobs.unfinished_tasks == 0 else 1)
                jobs.put(url)
                log(f"+  Encolado ({pending} antes): {url}")
            if urls or len(buf) > 500:
                buf = ""
        time.sleep(0.02)

    if jobs.unfinished_tasks:
        log(f"Esperando {jobs.unfinished_tasks} descarga(s) pendientes... (Ctrl+C para cortar)")
        jobs.join()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
    print("Chau!")
