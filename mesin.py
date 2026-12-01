import os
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

def ambil_teks_youtube(video_id):
    # Jalur 1: Lewat Supadata API (Tembus blokir IP Cloud!)
    supadata_key = os.environ.get("SUPADATA_API_KEY", "")
    if supadata_key:
        endpoint = "https://supadata.ai"
        res = requests.get(
            endpoint,
            params={"videoId": video_id, "text": "true"},
            headers={"x-api-key": supadata_key},
            timeout=15
        )
        if res.status_code == 200:
            data = res.json()
            if data.get("content"):
                return data["content"]


    # Jalur 2: Cadangan langsung (untuk pemakaian di laptop lokal)
    try:
        ytt_api = YouTubeTranscriptApi()
        hasil = ytt_api.fetch(video_id, languages=["id", "en"])
        return " ".join([baris.text for baris in hasil])
    except Exception:
        raise ValueError(
            "Server cloud diblokir YouTube. Pastikan SUPADATA_API_KEY asli sudah dipasang di menu Secrets Streamlit Cloud!"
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
