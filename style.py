import streamlit as st

def pasang_tema():
    st.markdown("""
    <style>
        @import url('https://googleapis.com');

        /* Latar Belakang Luar Angkasa Hitam Pekat */
        .stApp {
            background-color: #050507 !important;
            background-image: 
                radial-gradient(white, rgba(255,255,255,.2) 2px, transparent 4px),
                radial-gradient(white, rgba(255,255,255,.15) 1px, transparent 3px),
                radial-gradient(#FFD600, rgba(255,214,0,.2) 1.5px, transparent 3px);
            background-size: 550px 550px, 350px 350px, 250px 250px;
            background-position: 0 0, 40px 60px, 130px 270px;
            color: #ffffff;
            font-family: 'Plus Jakarta Sans', sans-serif;
            overflow-x: hidden;
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        /* Sidebar Kiri Ala Gambar 1 (Gelap dengan Garis Kuning Tipis) */
        section[data-testid="stSidebar"] {
            background: rgba(10, 10, 14, 0.92) !important;
            border-right: 1px solid rgba(255, 214, 0, 0.25) !important;
            backdrop-filter: blur(12px);
        }

        /* Efek Horizon Bulan / Planet Kuning Glowing di Bagian Bawah Layar (Ala Gambar 2) */
        .moon-horizon {
            position: fixed;
            bottom: -48vh;
            left: 50%;
            transform: translateX(-50%);
            width: 140vw;
            height: 60vh;
            border-radius: 50%;
            background: radial-gradient(circle at 50% 0%, #3d3300 0%, #141100 35%, #050507 70%);
            border-top: 3px solid #FFD600;
            box-shadow: 
                0 -15px 60px rgba(255, 214, 0, 0.45),
                0 -40px 120px rgba(255, 214, 0, 0.2),
                inset 0 20px 50px rgba(255, 214, 0, 0.35);
            pointer-events: none;
            z-index: 0;
        }

        /* Orbit Tata Surya & Planet Kecil Melayang */
        .solar-orbit {
            position: fixed;
            top: 8%;
            right: 6%;
            width: 180px;
            height: 180px;
            border: 1px dashed rgba(255, 214, 0, 0.25);
            border-radius: 50%;
            pointer-events: none;
            z-index: 0;
            animation: putar 28s linear infinite;
        }
        .planet-dot {
            position: absolute;
            top: -6px;
            left: 50%;
            width: 12px;
            height: 12px;
            background: #FFD600;
            border-radius: 50%;
            box-shadow: 0 0 15px #FFD600, 0 0 30px #FFD600;
        }
        .sun-core {
            position: fixed;
            top: calc(8% + 68px);
            right: calc(6% + 68px);
            width: 44px;
            height: 44px;
            background: radial-gradient(circle, #FFF59D 0%, #FFD600 60%, #F59E0B 100%);
            border-radius: 50%;
            box-shadow: 0 0 35px rgba(255, 214, 0, 0.8);
            pointer-events: none;
            z-index: 0;
        }

        @keyframes putar {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        /* Judul Utama Sinematik (Perpaduan Tipografi Gambar 2 & Warna Kuning) */
        .hero-title {
            text-align: center;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 3.6rem;
            font-weight: 800;
            color: #FFD600;
            text-shadow: 0 0 30px rgba(255, 214, 0, 0.55);
            margin-top: 0px;
            margin-bottom: 4px;
            letter-spacing: -1.5px;
            position: relative;
            z-index: 2;
        }
        .hero-sub {
            text-align: center;
            font-size: 0.78rem;
            letter-spacing: 3px;
            text-transform: uppercase;
            color: #000000;
            background: #FFD600;
            display: table;
            margin: 0 auto 24px auto;
            padding: 3px 14px;
            font-weight: 800;
            border-radius: 4px;
            box-shadow: 0 0 15px rgba(255, 214, 0, 0.5);
            position: relative;
            z-index: 2;
        }

        /* Search Bar Melengkung Glowing */
        .stTextInput > div > div > input, .stTextArea textarea {
            background-color: rgba(14, 14, 18, 0.9) !important;
            color: #ffffff !important;
            border: 1.5px solid #FFD600 !important;
            border-radius: 999px !important;
            padding: 15px 24px !important;
            font-size: 1rem !important;
            box-shadow: 0 0 25px rgba(255, 214, 0, 0.2) !important;
        }
        .stTextArea textarea {
            border-radius: 18px !important;
        }

        /* Tombol Kuning Menyala */
        .stButton > button[kind="primary"] {
            background: #FFD600 !important;
            color: #000000 !important;
            border: none !important;
            border-radius: 999px !important;
            padding: 14px 28px !important;
            font-weight: 800 !important;
            font-size: 1rem !important;
            box-shadow: 0 0 25px rgba(255, 214, 0, 0.55) !important;
            transition: all 0.25s ease !important;
        }
        .stButton > button[kind="primary"]:hover {
            background: #FFE838 !important;
            transform: translateY(-2px);
            box-shadow: 0 0 40px rgba(255, 214, 0, 0.9) !important;
        }

        /* Kartu Hasil Kaca Gelap (Glassmorphism) */
        .result-section {
            background: rgba(14, 14, 18, 0.85);
            backdrop-filter: blur(14px);
            border-left: 4px solid #FFD600;
            border-top: 1px solid rgba(255, 214, 0, 0.3);
            border-right: 1px solid rgba(255, 214, 0, 0.15);
            border-bottom: 1px solid rgba(255, 214, 0, 0.15);
            border-radius: 16px;
            padding: 20px 24px;
            margin-bottom: 16px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.65);
            position: relative;
            z-index: 2;
        }
        .section-header {
            color: #FFD600;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.1rem;
            font-weight: 800;
            letter-spacing: 1px;
            margin-bottom: 10px;
        }

        /* Status Bar Bawah Ala Gambar 2 */
        .hud-footer {
            position: fixed;
            bottom: 12px;
            right: 24px;
            font-size: 0.72rem;
            letter-spacing: 2px;
            color: rgba(255, 214, 0, 0.75);
            font-weight: 700;
            z-index: 1;
            pointer-events: none;
        }
    </style>

    <!-- Elemen Tata Surya & Lengkungan Bulan -->
    <div class="sun-core"></div>
    <div class="solar-orbit"><div class="planet-dot"></div></div>
    <div class="moon-horizon"></div>
    <div class="hud-footer">SYSTEM // ORBITAL SUMMARIZER</div>
    """, unsafe_allow_html=True)
