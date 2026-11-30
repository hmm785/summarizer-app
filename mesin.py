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
    if parsed_url.hostname in ("youtube.com", "://youtube.com", "://youtube.com"):
        if parsed_url.path == "/watch":
            daftar_v = parse_qs(parsed_url.query).get("v")
            return next(iter(daftar_v)) if daftar_v else None
        if parsed_url.path.startswith(("/shorts/", "/embed/", "/v/")):
            bagian_path = parsed_url.path.split("/")
            return bagian_path.pop(2) if len(bagian_path) > 2 else None
    return None

def ambil_teks_youtube(video_id):
    sesi = requests.Session()
    sesi.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        "Accept-Language": "id-ID,id;q=0.9,en-US;q=0.8,en;q=0.7"
    })
    for percobaan in range(1, 4):
        try:
            ytt_api = YouTubeTranscriptApi(http_client=sesi)
            hasil = ytt_api.fetch(video_id, languages=["id", "en"])
            return " ".join([baris.text for baris in hasil])
        except Exception as e:
            if percobaan < 3:
                time.sleep(1.5)
            else:
                raise e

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
