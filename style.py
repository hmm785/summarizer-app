import streamlit as st

def pasang_tema():
    with open("tema.css", "r", encoding="utf-8") as f:
        css = f.read()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    st.markdown("""
    <div class="galaxy-nebula"></div>
    <div class="meteor"></div>
    <div class="sun-core"></div>
    <div class="solar-orbit"><div class="planet-dot"></div></div>
    <div class="solar-orbit-outer"><div class="planet-outer"></div></div>
    <div class="saturn-wrapper"><div class="saturn-body"></div><div class="saturn-ring"></div></div>

    <!-- Siluet Galactus dengan Tanduk Helm & Mata Biru Menyala -->
    <div class="galactus-backdrop">
        <svg viewBox="0 0 500 500" width="100%" height="100%" xmlns="http://w3.org">
            <defs>
                <radialGradient id="bodyGrad" cx="50%" cy="35%" r="65%">
                    <stop offset="0%" stop-color="#1e293b" stop-opacity="0.85"/>
                    <stop offset="60%" stop-color="#0f172a" stop-opacity="0.95"/>
                    <stop offset="100%" stop-color="#040406" stop-opacity="1"/>
                </radialGradient>
                <linearGradient id="eyeFlare" x1="0%" y1="50%" x2="100%" y2="50%">
                    <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
                    <stop offset="35%" stop-color="#38bdf8" stop-opacity="0.8"/>
                    <stop offset="50%" stop-color="#ffffff" stop-opacity="1"/>
                    <stop offset="65%" stop-color="#38bdf8" stop-opacity="0.8"/>
                    <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
                </linearGradient>
            </defs>
            
            <!-- Bahu & Tubuh Raksasa -->
            <path d="M 40 500 L 70 360 Q 150 320 250 320 Q 350 320 430 360 L 460 500 Z" fill="url(#bodyGrad)"/>
            <!-- Lingkaran Energi Dada -->
            <circle cx="250" cy="405" r="34" fill="none" stroke="#334155" stroke-width="4" opacity="0.6"/>
            <circle cx="250" cy="405" r="18" fill="none" stroke="#475569" stroke-width="2" opacity="0.5"/>

            <!-- Tanduk Helm Kiri & Kanan Khas Galactus -->
            <path d="M 195 210 L 130 195 L 115 100 L 145 95 L 160 165 L 200 175 Z" fill="url(#bodyGrad)"/>
            <path d="M 305 210 L 370 195 L 385 100 L 355 95 L 340 165 L 300 175 Z" fill="url(#bodyGrad)"/>

            <!-- Mahkota / Helm Atas -->
            <path d="M 195 245 L 195 145 L 220 75 L 250 55 L 280 75 L 305 145 L 305 245 Q 250 285 195 245 Z" fill="url(#bodyGrad)"/>
            
            <!-- Wajah & Bayangan Rahang -->
            <path d="M 208 185 L 292 185 L 282 255 Q 250 278 218 255 Z" fill="#090d16"/>

            <!-- Mata Biru Menyala & Kilauan Horisontal (Lens Flare) -->
            <g class="galactus-eyes-glow">
                <ellipse cx="250" cy="198" rx="140" ry="2.5" fill="url(#eyeFlare)"/>
                <ellipse cx="230" cy="198" rx="11" ry="4.5" fill="#e0f2fe"/>
                <ellipse cx="270" cy="198" rx="11" ry="4.5" fill="#e0f2fe"/>
            </g>
        </svg>
    </div>

    <div class="cosmic-mist"></div>
    <div class="moon-horizon"></div>
    <div class="hud-footer">SYSTEM // GALACTIC SUMMARIZER</div>
    """, unsafe_allow_html=True)
