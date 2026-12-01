import streamlit as st
from style import pasang_tema
from mesin import ambil_id_youtube, ambil_teks_youtube, ambil_teks_artikel, buat_ringkasan

# Sidebar dibuka otomatis (expanded) agar menu fitur samping tampil seperti referensi gambar 1
st.set_page_config(
    page_title="Summarizer",
    page_icon="🪐",
    layout="wide",
    initial_sidebar_state="expanded"
)
pasang_tema()

# --- MENU FITUR DI SAMPING (ALA REFERENSI GAMBAR 1) ---
with st.sidebar:
    st.markdown("<h2 style='color:#FFD600; font-family:Space Grotesk;'>🪐 Navigasi Fitur</h2>", unsafe_allow_html=True)
    mode_sumber = st.radio(
        "Pilih Sumber Konten:",
        ["🎬 Video YouTube", "📰 Artikel Berita", "📝 Teks Langsung"],
        index=0
    )
    
    st.divider()
    st.markdown("<p style='color:#FFD600; font-weight:700;'>⚙️ Pengaturan Hasil</p>", unsafe_allow_html=True)
    bahasa = st.selectbox("Bahasa Output:", ["Bahasa Indonesia", "English"])
    format_ringkasan = st.selectbox("Gaya Penyajian:", ["Bullet Points", "Singkat (Short)", "Paragraf Rapi"])
    
    st.divider()
    st.caption("💡 **Tips:** Gunakan menu samping ini untuk berpindah mode sumber kapan saja.")

# --- AREA UTAMA TENGAH (ALA REFERENSI GAMBAR 2) ---
st.markdown("<div class='hero-title'>Summarizer</div>", unsafe_allow_html=True)
st.markdown("<div class='hero-sub'>EKSPLORASI INTI INFORMASI DALAM HITUNGAN DETIK</div>", unsafe_allow_html=True)

_, col_tengah, _ = st.columns([0.8, 2.8, 0.8])
with col_tengah:
    link = ""
    teks_manual = ""
    
    if mode_sumber == "🎬 Video YouTube":
        link = st.text_input("URL YouTube", placeholder="🔗 Tempel link video YouTube di sini (youtu.be / youtube.com)...", label_visibility="collapsed")
    elif mode_sumber == "📰 Artikel Berita":
        link = st.text_input("URL Berita", placeholder="🌐 Tempel link artikel berita online di sini...", label_visibility="collapsed")
    else:
        teks_manual = st.text_area("Teks Manual", placeholder="📝 Tempel (paste) teks panjang, transkrip, atau catatan di sini...", label_visibility="collapsed", height=150)

    _, col_btn, _ = st.columns([1, 1.5, 1])
    with col_btn:
        tombol_klik = st.button("⚡ Ringkas Sekarang", type="primary", use_container_width=True)

st.write("") # Spasi napas sebelum area hasil

# --- AREA HASIL TERSUSUN RAPI ---
if tombol_klik:
    if not link.strip() and not teks_manual.strip():
        st.warning("⚠️ Masukkan link atau teks terlebih dahulu pada kolom di atas!")
    else:
        try:
            col_kiri, col_kanan = st.columns([1, 1.45], gap="large")
            
            with col_kiri:
                with st.container(border=True):
                    if mode_sumber == "📝 Teks Langsung":
                        st.markdown("### 📝 Sumber Teks")
                        teks_sumber = teks_manual.strip()
                        jenis = "teks catatan"
                    elif mode_sumber == "🎬 Video YouTube":
                        video_id = ambil_id_youtube(link.strip())
                        if not video_id:
                            raise ValueError("Link yang dimasukkan bukan link YouTube yang valid.")
                        st.markdown("### 🎬 Preview Video")
                        st.video(f"https://youtube.com{video_id}")
                        with st.spinner("Mengambil transkrip dari orbit..."):
                            teks_sumber = ambil_teks_youtube(video_id)
                            jenis = "transkrip video YouTube"
                    else:
                        st.markdown("### 📰 Sumber Artikel")
                        st.write(link)
                        with st.spinner("Mengekstrak teks berita..."):
                            teks_sumber = ambil_teks_artikel(link.strip())
                            jenis = "artikel berita"
                            
                    st.caption(f"Total karakter diproses: **{len(teks_sumber):,} huruf**")

            with col_kanan:
                with st.spinner("⚡ Menyusun ringkasan..."):
                    hasil_mentah = buat_ringkasan(teks_sumber, jenis, bahasa, format_ringkasan)
                
                # Bersihkan tanda kurung siku yang kadang muncul dari format prompt
                hasil_bersih = hasil_mentah.replace("[", "").replace("]", "")
                bagian = hasil_bersih.split("===BAGIAN===")
                
                if len(bagian) >= 3:
                    inti, poin, kesimpulan = bagian.pop(0), bagian.pop(0), bagian.pop(0)
                    st.markdown(f"<div class='result-section'><div class='section-header'>⚡ INTI UTAMA</div><div>{inti.strip()}</div></div>", unsafe_allow_html=True)
                    st.markdown("<div class='result-section'><div class='section-header'>📌 POIN-POIN PENTING</div>", unsafe_allow_html=True)
                    st.markdown(poin.strip())
                    st.markdown("</div>", unsafe_allow_html=True)
                    st.markdown(f"<div class='result-section'><div class='section-header'>💡 KESIMPULAN</div><div>{kesimpulan.strip()}</div></div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div class='result-section'>{hasil_bersih}</div>", unsafe_allow_html=True)

                hasil_download = hasil_bersih.replace("===BAGIAN===", "\n\n---\n\n")
                st.download_button("📥 Download Hasil Ringkasan (.md)", data=hasil_download, file_name="ringkasan.md", mime="text/markdown", use_container_width=True)

        except Exception as error:
            st.error(f"❌ Terjadi kesalahan: {error}")
