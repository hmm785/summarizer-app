import streamlit as st

def pasang_tema():
    st.markdown("""
    <style>
        .stApp {
            background: radial-gradient(ellipse at top, #1f1a00 0%, #09090b 55%, #000000 100%);
            color: #ffffff;
            overflow-x: hidden;
        }
        header[data-testid="stHeader"] { background: transparent; }

        /* Animasi Bintang Jatuh */
        .shooting-stars {
            position: fixed; top: 0; left: 0; width: 100vw; height: 100vh;
            pointer-events: none; z-index: 0; overflow: hidden;
        }
        .star {
            position: absolute; width: 130px; height: 2px;
            background: linear-gradient(90deg, #FFD600, rgba(255, 214, 0, 0));
            border-radius: 999px; filter: drop-shadow(0 0 8px #FFD600);
            animation: jatuh 4s linear infinite; opacity: 0;
        }
        .star:nth-child(1) { top: 5%; left: 85%; animation-delay: 0s; animation-duration: 3.5s; }
        .star:nth-child(2) { top: 15%; left: 60%; animation-delay: 1.4s; animation-duration: 4.2s; }
        .star:nth-child(3) { top: 8%; left: 35%; animation-delay: 2.8s; animation-duration: 3.8s; }
        .star:nth-child(4) { top: 25%; left: 95%; animation-delay: 0.7s; animation-duration: 4.5s; }
        .star:nth-child(5) { top: 2%; left: 50%; animation-delay: 2.1s; animation-duration: 3.2s; }

        @keyframes jatuh {
            0% { transform: rotate(-35deg) translateX(0); opacity: 1; }
            70% { opacity: 1; }
            100% { transform: rotate(-35deg) translateX(-900px); opacity: 0; }
        }

        /* Judul Kuning Menyala */
        .hero-title {
            text-align: center; font-size: 3.5rem; font-weight: 900;
            color: #FFD600; text-shadow: 0 0 30px rgba(255, 214, 0, 0.6);
            margin-top: 5px; margin-bottom: 8px; letter-spacing: -1px;
        }

        /* Pil Kategori */
        .pill-container { display: flex; justify-content: center; gap: 12px; margin-bottom: 24px; }
        .pill-badge {
            background: #141417; border: 1px solid #3f3f46; color: #e4e4e7;
            padding: 6px 18px; border-radius: 999px; font-size: 0.85rem; font-weight: 600;
        }
        .pill-active {
            background: rgba(255, 214, 0, 0.15); border: 1px solid #FFD600;
            color: #FFD600; box-shadow: 0 0 15px rgba(255, 214, 0, 0.3);
        }

        /* Input & TextArea */
        .stTextInput > div > div > input, .stTextArea textarea {
            background-color: #121216 !important; color: #ffffff !important;
            border: 2px solid #FFD600 !important; border-radius: 18px !important;
            padding: 14px 20px !important; box-shadow: 0 0 20px rgba(255, 214, 0, 0.15) !important;
        }

        /* Tombol Kuning Menyala */
        .stButton > button[kind="primary"] {
            background: #FFD600 !important; color: #000000 !important;
            border: none !important; border-radius: 999px !important;
            padding: 14px 28px !important; font-weight: 900 !important; font-size: 1.05rem !important;
            box-shadow: 0 0 25px rgba(255, 214, 0, 0.5) !important; transition: all 0.2s ease !important;
        }
        .stButton > button[kind="primary"]:hover {
            background: #FFE600 !important; transform: scale(1.02);
            box-shadow: 0 0 35px rgba(255, 214, 0, 0.85) !important;
        }

        /* Kartu Hasil Rapi */
        .result-section {
            background: linear-gradient(145deg, #141418 0%, #0d0d10 100%);
            border-left: 5px solid #FFD600;
            border-top: 1px solid rgba(255, 214, 0, 0.25);
            border-right: 1px solid rgba(255, 214, 0, 0.25);
            border-bottom: 1px solid rgba(255, 214, 0, 0.25);
            border-radius: 16px; padding: 20px 24px; margin-bottom: 18px;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.5);
        }
        .section-header {
            color: #FFD600; font-size: 1.15rem; font-weight: 800; margin-bottom: 10px;
        }

        /* Baris Ikon Bulat */
        .icon-row { display: flex; justify-content: center; gap: 28px; margin: 22px 0 30px 0; flex-wrap: wrap; }
        .icon-item { display: flex; flex-direction: column; align-items: center; gap: 6px; }
        .icon-circle {
            width: 50px; height: 50px; border-radius: 50%; background: #141418;
            border: 2px solid #FFD600; display: flex; align-items: center; justify-content: center;
            font-size: 1.3rem; box-shadow: 0 0 15px rgba(255, 214, 0, 0.25);
        }
        .icon-label { font-size: 0.78rem; color: #d4d4d8; font-weight: 600; }
    </style>

    <div class="shooting-stars">
        <div class="star"></div><div class="star"></div><div class="star"></div>
        <div class="star"></div><div class="star"></div>
    </div>
    """, unsafe_allow_html=True)
