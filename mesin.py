import os
import re
import json
import requests
from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
import trafilatura
import yt_dlp
from groq import Groq

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY", ""),
    timeout=15.0
)

def ambil_id_youtube(url):
    parsed_url = urlparse(url)
    if parsed_url.hostname in ("youtu.be", "www.youtu.be"):
        return parsed_url.path[1:]
    if parsed_url.hostname in ("youtube.com", "://youtube.com", "://youtube.com"):
        if parsed_url.path == "/watch":
            daftar_v = parse_qs(parsed_url.query).get("v")
            return next(iter(daftar_v)) if daftar_v else None
        if parsed_url.path.startswith(("/shorts/", "/embed/", "/v/")):
            bagian_path = parsed_url.path.split("/")
            return bagian_path.pop(2) if len(bagian_path) > 2 else None
    return None

def ambil_via_ytdlp(video_id):
    """Mengambil subtitle via yt-dlp dengan menyamar sebagai klien aplikasi YouTube Android."""
    url = f"https://://youtube.com/watch?v={video_id}"
    opsi = {
        "skip_download": True,
        "writesubtitles": True,
        "writeautomaticsub": True,
        "subtitleslangs": ["id", "en"],
        "quiet": True,
        "no_warnings": True,
        "extractor_args": {"youtube": {"player_client": ["android", "ios"]}},
    }
    with yt_dlp.YoutubeDL(opsi) as ydl:
        info = ydl.extract_info(url, download=False)
        subtitles = info.get("subtitles", {})
        auto_caps = info.get("automatic_captions", {})
        
        # Cari subtitle Indonesia dulu, lalu Inggris
        for kode in ["id", "en"]:
            daftar_sub = subtitles.get(kode) or auto_caps.get(kode)
            if daftar_sub:
                for item in daftar_sub:
                    if item.get("ext") in ("json3", "vtt", "srv1"):
                        res = requests.get(item.get("url"), timeout=10)
                        if res.status_code == 200:
                            # Bersihkan tag XML/JSON/VTT menjadi teks murni
                            teks_bersih = re.sub(r"<[^>]+>", " ", res.text)
                            baris = [
                                b.strip() for b in teks_bersih.splitlines()
                                if b.strip() and "-->" not in b and not b.strip().isdigit() and not b.startswith("WEBVTT")
                            ]
                            hasil_gabung = " ".join(baris)
                            if len(hasil_gabung) > 50:
                                return hasil_gabung
    return None

def ambil_teks_youtube(video_id):
    # Jalur 1: Coba via yt-dlp Android Client (paling ampuh di server cloud)
    try:
        teks_ytdlp = ambil_via_ytdlp(video_id)
        if teks_ytdlp:
            return teks_ytdlp
    except Exception:
        pass

    # Jalur 2: Cadangan via youtube-transcript-api
    try:
        ytt_api = YouTubeTranscriptApi()
        hasil = ytt_api.fetch(video_id, languages=["id", "en"])
        return " ".join([baris.text for baris in hasil])
    except Exception:
        raise ValueError(
            "YouTube memblokir IP server cloud untuk video ini. "
            "Jika terjadi pada video tertentu, kamu tetap bisa salin transkrip dari YouTube lalu tempel di kotak teks manual!"
        )

def ambil_teks_artikel(url):
    halaman_html = trafilatura.fetch_url(url)
    if not halaman_html:
        raise ValueError("Gagal mengunduh halaman web.")
    teks_bersih = trafilatura.extract(halaman_html)
    if not teks_bersih:
        raise ValueError("Tidak ada teks artikel yang bisa diekstrak.")
    return teks_bersih

def buat_ringkasan(teks, jenis_sumber, bahasa, format_ringkasan):
    teks_aman = teks[:15000]
    prompt = f"""
    Buatkan ringkasan dari {jenis_sumber} berikut dalam bahasa: {bahasa}.
    Gaya penyampaian: {format_ringkasan}.
    
    WAJIB pisahkan hasil menjadi tepat 3 bagian menggunakan tanda pemisah '===BAGIAN===':
    
    [Tulis 1-2 kalimat paling inti di sini]
    ===BAGIAN===
    [Tulis poin-poin penting secara rapi dengan bullet points di sini]
    ===BAGIAN===
    [Tulis kesimpulan atau langkah aksi utama di sini]

    Teks sumber:
    {teks_aman}
    """
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": prompt}],
        model="openai/gpt-oss-120b",
    )
    pilihan_pertama = next(iter(chat_completion.choices))
    return pilihan_pertama.message.content
