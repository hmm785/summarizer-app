import os
import time
import requests
from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
import trafilatura
from groq import Groq

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY", ""),
    timeout=15.0
)

def ambil_id_youtube(url):
    parsed_url = urlparse(url)
    if parsed_url.hostname in ("youtu.be", "www.youtu.be"):
        return parsed_url.path[1:]
    if parsed_url.hostname in ("youtube.com", "www.youtube.com", "m.youtube.com"):
        if parsed_url.path == "/watch":
            daftar_v = parse_qs(parsed_url.query).get("v")
            return next(iter(daftar_v)) if daftar_v else None
        if parsed_url.path.startswith(("/shorts/", "/embed/", "/v/")):
            bagian_path = parsed_url.path.split("/")
            return bagian_path.pop(2) if len(bagian_path) > 2 else None
    return None

def ambil_via_piped(video_id):
    """Jalur cadangan mengambil transkrip via server Piped jika IP Cloud diblokir YouTube."""
    server_piped = [
        "https://kavin.rocks",
        "https://adminforge.de",
        "https://projectsegfau.lt"
    ]
    for host in server_piped:
        try:
            res = requests.get(f"{host}/streams/{video_id}", timeout=8)
            if res.status_code == 200:
                data = res.json()
                subtitles = data.get("subtitles", [])
                # Prioritaskan bahasa Indonesia lalu Inggris
                sub_pilih = None
                for kode in ["id", "en"]:
                    for s in subtitles:
                        if s.get("code", "").startswith(kode):
                            sub_pilih = s.get("url")
                            break
                    if sub_pilih:
                        break
                if not sub_pilih and subtitles:
                    sub_pilih = next(iter(subtitles)).get("url")
                
                if sub_pilih:
                    vtt_text = requests.get(sub_pilih, timeout=8).text
                    # Bersihkan timestamp VTT menjadi teks bersih
                    baris_bersih = [
                        b.strip() for b in vtt_text.splitlines()
                        if b.strip() and "-->" not in b and not b.strip().isdigit() and not b.startswith("WEBVTT")
                    ]
                    if baris_bersih:
                        return " ".join(baris_bersih)
        except Exception:
            continue
    return None

def ambil_teks_youtube(video_id):
    # Jalur 1: Coba langsung via youtube-transcript-api
    try:
        ytt_api = YouTubeTranscriptApi()
        hasil = ytt_api.fetch(video_id, languages=["id", "en"])
        return " ".join([baris.text for baris in hasil])
    except Exception:
        # Jalur 2: Jika IP server cloud diblokir YouTube, gunakan jalur cadangan Piped
        teks_cadangan = ambil_via_piped(video_id)
        if teks_cadangan:
            return teks_cadangan
        raise ValueError(
            "YouTube memblokir IP server cloud untuk video ini. "
            "Solusi cepat: salin transkrip dari deskripsi YouTube lalu paste di kotak teks manual di bawah kolom link!"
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
