import streamlit as st

def pasang_tema():
    st.markdown("""
    <style>
        @import url('https://googleapis.com');

        .stApp {
            background-color: #040406 !important;
            background-image: 
                radial-gradient(white, rgba(255,255,255,.25) 1.5px, transparent 3px),
                radial-gradient(#FFD600, rgba(255,214,0,.25) 1.5px, transparent 3px),
                radial-gradient(white, rgba(255,255,255,.15) 1px, transparent 2px);
            background-size: 500px 500px, 320px 320px, 210px 210px;
            background-position: 0 0, 80px 120px, 190px 40px;
            color: #ffffff;
            font-family: 'Plus Jakarta Sans', sans-serif;
            overflow-x: hidden;
        }
        header[data-testid="stHeader"] { background: transparent !important; }
        section[data-testid="stSidebar"] {
            background: rgba(8, 8, 12, 0.92) !important;
            border-right: 1px solid rgba(255, 214, 0, 0.25) !important;
            backdrop-filter: blur(12px);
        }

        /* Galaksi Nebula Emas */
        .galaxy-nebula {
            position: fixed; top: -10vh; left: 50%;
            transform: translateX(-50%) rotate(-12deg);
            width: 85vw; height: 42vh;
            background: radial-gradient(ellipse at center, rgba(255, 214, 0, 0.16) 0%, rgba(245, 158, 11, 0.06) 45%, transparent 75%);
            filter: blur(35px); pointer-events: none; z-index: 0;
            animation: napasGalaksi 8s ease-in-out infinite alternate;
        }
        @keyframes napasGalaksi {
            0% { opacity: 0.65; transform: translateX(-50%) rotate(-12deg) scale(0.95); }
            100% { opacity: 1; transform: translateX(-50%) rotate(-10deg) scale(1.05); }
        }

        /* Lengkungan Horizon Bulan */
        .moon-horizon {
            position: fixed; bottom: -48vh; left: 50%;
            transform: translateX(-50%); width: 140vw; height: 60vh; border-radius: 50%;
            background: radial-gradient(circle at 50% 0%, #3d3300 0%, #141100 35%, #040406 70%);
            border-top: 3px solid #FFD600;
            box-shadow: 0 -15px 60px rgba(255, 214, 0, 0.45), 0 -40px 120px rgba(255, 214, 0, 0.2), inset 0 20px 50px rgba(255, 214, 0, 0.35);
            pointer-events: none; z-index: 0;
        }

        /* Sistem Tata Surya & Orbit */
        .solar-orbit-outer {
            position: fixed; top: 5%; right: 4%; width: 220px; height: 220px;
            border: 1px dashed rgba(255, 214, 0, 0.2); border-radius: 50%;
            pointer-events: none; z-index: 0; animation: putar 38s linear infinite;
        }
        .planet-outer {
            position: absolute; bottom: 22px; left: 22px; width: 9px; height: 9px;
            background: #FDE047; border-radius: 50%; box-shadow: 0 0 12px #FFD600;
        }
        .solar-orbit {
            position: fixed; top: calc(5% + 35px); right: calc(4% + 35px); width: 150px; height: 150px;
            border: 1px solid rgba(255, 214, 0, 0.28); border-radius: 50%;
            pointer-events: none; z-index: 0; animation: putar 20s linear infinite;
        }
        .planet-dot {
            position: absolute; top: -5px; left: 50%; width: 11px; height: 11px;
            background: #FFD600; border-radius: 50%; box-shadow: 0 0 15px #FFD600, 0 0 25px #FFD600;
        }
        .sun-core {
            position: fixed; top: calc(5% + 88px); right: calc(4% + 88px); width: 44px; height: 44px;
            background: radial-gradient(circle, #FFF9C4 0%, #FFD600 60%, #D97706 100%);
            border-radius: 50%; box-shadow: 0 0 40px rgba(255, 214, 0, 0.85);
            pointer-events: none; z-index: 0;
        }
        /* Planet Bercincin Saturnus */
        .saturn-wrapper {
            position: fixed; bottom: 18%; left: 6%; width: 70px; height: 70px;
            pointer-events: none; z-index: 0; animation: melayang 6s ease-in-out infinite alternate;
        }
        .saturn-body {
            position: absolute; top: 17px; left: 17px; width: 36px; height: 36px; border-radius: 50%;
            background: radial-gradient(circle at 30% 30%, #FEF08A, #CA8A04 75%, #422006 100%);
            box-shadow: 0 0 20px rgba(255, 214, 0, 0.4);
        }
        .saturn-ring {
            position: absolute; top: 27px; left: 0px; width: 70px; height: 16px;
            border: 2.5px solid rgba(255, 214, 0, 0.65); border-radius: 50%;
            transform: rotate(-22deg); box-shadow: 0 0 12px rgba(255, 214, 0, 0.35);
        }

        /* Bintang Jatuh & Animasi */
        .meteor {
            position: fixed; top: 12%; left: 75%; width: 110px; height: 1.5px;
            background: linear-gradient(90deg, #FFD600, transparent);
            filter: drop-shadow(0 0 6px #FFD600); animation: meteorJatuh 7s linear infinite;
            opacity: 0; pointer-events: none; z-index: 0;
        }
        @keyframes meteorJatuh {
            0% { transform: rotate(-32deg) translateX(0); opacity: 0; }
            5% { opacity: 1; }
            25% { transform: rotate(-32deg) translateX(-750px); opacity: 0; }
            100% { opacity: 0; }
        }
        @keyframes putar { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        @keyframes melayang { 0% { transform: translateY(0px); } 100% { transform: translateY(-12px); } }

        /* Judul, Tombol, & Kartu Hasil */
        .hero-title {
            text-align: center; font-family: 'Space Grotesk', sans-serif; font-size: 3.6rem;
            font-weight: 800; color: #FFD600; text-shadow: 0 0 30px rgba(255, 214, 0, 0.55);
            margin-top: 0px; margin-bottom: 4px; letter-spacing: -1.5px; position: relative; z-index: 2;
        }
        .hero-sub {
            text-align: center; font-size: 0.78rem; letter-spacing: 3px; text-transform: uppercase;
            color: #000000; background: #FFD600; display: table; margin: 0 auto 24px auto;
            padding: 3px 14px; font-weight: 800; border-radius: 4px;
            box-shadow: 0 0 15px rgba(255, 214, 0, 0.5); position: relative; z-index: 2;
        }
        .stTextInput > div > div > input, .stTextArea textarea {
            background-color: rgba(14, 14, 18, 0.9) !important; color: #ffffff !important;
            border: 1.5px solid #FFD600 !important; border-radius: 999px !important;
            padding: 15px 24px !important; font-size: 1rem !important;
            box-shadow: 0 0 25px rgba(255, 214, 0, 0.2) !important;
        }
        .stTextArea textarea { border-radius: 18px !important; }
        .stButton > button[kind="primary"] {
            background: #FFD600 !important; color: #000000 !important; border: none !important;
            border-radius: 999px !important; padding: 14px 28px !important; font-weight: 800 !important;
            font-size: 1rem !important; box-shadow: 0 0 25px rgba(255, 214, 0, 0.55) !important;
            transition: all 0.25s ease !important;
        }
        .stButton > button[kind="primary"]:hover {
            background: #FFE838 !important; transform: translateY(-2px);
            box-shadow: 0 0 40px rgba(255, 214, 0, 0.9) !important;
        }
        .result-section {
            background: rgba(14, 14, 18, 0.85); backdrop-filter: blur(14px);
            border-left: 4px solid #FFD600; border-top: 1px solid rgba(255, 214, 0, 0.3);
            border-right: 1px solid rgba(255, 214, 0, 0.15); border-bottom: 1px solid rgba(255, 214, 0, 0.15);
            border-radius: 16px; padding: 20px 24px; margin-bottom: 16px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.65); position: relative; z-index: 2;
        }
        .section-header {
            color: #FFD600; font-family: 'Space Grotesk', sans-serif; font-size: 1.1rem;
            font-weight: 800; letter-spacing: 1px; margin-bottom: 10px;
        }
        .hud-footer {
            position: fixed; bottom: 12px; right: 24px; font-size: 0.72rem; letter-spacing: 2px;
            color: rgba(255, 214, 0, 0.75); font-weight: 700; z-index: 1; pointer-events: none;
        }
    </style>

    <div class="galaxy-nebula"></div>
    <div class="meteor"></div>
    <div class="sun-core"></div>
    <div class="solar-orbit"><div class="planet-dot"></div></div>
    <div class="solar-orbit-outer"><div class="planet-outer"></div></div>
    <div class="saturn-wrapper">
        <div class="saturn-body"></div>
        <div class="saturn-ring"></div>
    </div>
    <div class="moon-horizon"></div>
    <div class="hud-footer">SYSTEM // GALACTIC SUMMARIZER</div>
    """, unsafe_allow_html=True)
        header[data-testid="stHeader"] { background: transparent !important; }
        [data-testid="stAppViewContainer"] { background: transparent !important; }
