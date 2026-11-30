import streamlit as st
from style import pasang_tema
from mesin import ambil_id_youtube, ambil_teks_youtube, ambil_teks_artikel, buat_ringkasan

st.set_page_config(page_title="Summarizer", page_icon="⚡", layout="wide", initial_sidebar_state="collapsed")
pasang_tema()

# --- JUDUL & PIL KATEGORI ---
st.markdown("<div class='hero-title'>Summarizer</div>", unsafe_allow_html=True)
st.markdown("""
<div class="pill-container">
    <span class="pill-badge pill-active">🎬 Video YouTube</span>
    <span class="pill-badge">📰 Artikel Berita</span>
    <span class="pill-badge">📝 Teks Langsung</span>
</div>
""", unsafe_allow_html=True)

# --- KOTAK INPUT TENGAH ---
_, col_tengah, _ = st.columns([1, 2.6, 1])
with col_tengah:
    link = st.text_input("Link", placeholder="Paste link YouTube atau portal berita di sini...", label_visibility="collapsed")
    with st.expander("📝 Atau tempel (paste) langsung teks artikel/catatan di sini"):
        teks_manual = st.text_area("Teks Manual", placeholder="Tempel teks panjang di sini...", label_visibility="collapsed", height=120)

    c1, c2, c3 = st.columns([1, 1, 1.2])
    with c1:
        bahasa = st.selectbox("Bahasa", ["Bahasa Indonesia", "English"], label_visibility="collapsed")
    with c2:
        format_ringkasan = st.selectbox("Format", ["Bullet Points", "Singkat (Short)", "Paragraf Rapi"], label_visibility="collapsed")
    with c3:
        tombol_klik = st.button("⚡ Ringkas Sekarang", type="primary", use_container_width=True)

st.markdown("""
<div class="icon-row">
    <div class="icon-item"><div class="icon-circle">🎬</div><span class="icon-label">YouTube</span></div>
    <div class="icon-item"><div class="icon-circle">📰</div><span class="icon-label">Berita</span></div>
    <div class="icon-item"><div class="icon-circle">📌</div><span class="icon-label">Poin Rapi</span></div>
    <div class="icon-item"><div class="icon-circle">🌠</div><span class="icon-label">Instan</span></div>
    <div class="icon-item"><div class="icon-circle">📥</div><span class="icon-label">Simpan</span></div>
</div>
""", unsafe_allow_html=True)

# --- AREA HASIL TERSUSUN RAPI ---
if tombol_klik:
    if not link.strip() and not teks_manual.strip():
        st.warning("⚠️ Masukkan link YouTube/berita atau tempel teks terlebih dahulu!")
    else:
        try:
            col_kiri, col_kanan = st.columns([1, 1.45], gap="large")
            
            with col_kiri:
                with st.container(border=True):
                    if teks_manual.strip():
                        st.markdown("### 📝 Sumber Teks Langsung")
                        teks_sumber = teks_manual.strip()
                        jenis = "teks catatan"
                    else:
                        video_id = ambil_id_youtube(link.strip())
                        if video_id:
                            st.markdown("### 🎬 Sumber Video")
                            st.video(f"https://youtube.com{video_id}")
                            with st.spinner("Mengambil transkrip video..."):
                                teks_sumber = ambil_teks_youtube(video_id)
                                jenis = "transkrip video YouTube"
                        else:
                            st.markdown("### 📰 Sumber Artikel")
                            st.write(link)
                            with st.spinner("Mengekstrak isi berita..."):
                                teks_sumber = ambil_teks_artikel(link.strip())
                                jenis = "artikel berita"
                    st.caption(f"Total karakter diproses: **{len(teks_sumber):,} huruf**")

            with col_kanan:
                with st.spinner("⚡ Menyusun ringkasan rapi..."):
                    hasil_mentah = buat_ringkasan(teks_sumber, jenis, bahasa, format_ringkasan)
                
                bagian = hasil_mentah.split("===BAGIAN===")
                if len(bagian) >= 3:
                    inti, poin, kesimpulan = bagian.pop(0), bagian.pop(0), bagian.pop(0)
                    st.markdown(f"<div class='result-section'><div class='section-header'>⚡ INTI UTAMA</div><div>{inti.strip()}</div></div>", unsafe_allow_html=True)
                    st.markdown("<div class='result-section'><div class='section-header'>📌 POIN-POIN PENTING</div>", unsafe_allow_html=True)
                    st.markdown(poin.strip())
                    st.markdown("</div>", unsafe_allow_html=True)
                    st.markdown(f"<div class='result-section'><div class='section-header'>💡 KESIMPULAN</div><div>{kesimpulan.strip()}</div></div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div class='result-section'>{hasil_mentah}</div>", unsafe_allow_html=True)

                hasil_download = hasil_mentah.replace("===BAGIAN===", "\n\n---\n\n")
                st.download_button("📥 Download Hasil Ringkasan (.md)", data=hasil_download, file_name="ringkasan.md", mime="text/markdown", use_container_width=True)

        except Exception as error:
            st.error(f"❌ Terjadi kesalahan: {error}. Silakan klik tombol Ringkas Sekarang sekali lagi.")
