import streamlit as st

def pasang_tema():
    with open("tema.css", "r", encoding="utf-8") as f:
        css = f.read()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    html_asura = """
<div class="asura-silhouette">
<svg viewBox="0 0 800 700" width="100%" height="100%" xmlns="http://w3.org">
<defs>
<radialGradient id="haloGold" cx="50%" cy="45%" r="50%">
<stop offset="0%" stop-color="#FFD600" stop-opacity="0.35"/>
<stop offset="65%" stop-color="#CA8A04" stop-opacity="0.12"/>
<stop offset="100%" stop-color="#040406" stop-opacity="0"/>
</radialGradient>
<linearGradient id="asuraDark" x1="0%" y1="0%" x2="0%" y2="100%">
<stop offset="0%" stop-color="#18181b"/>
<stop offset="60%" stop-color="#09090b"/>
<stop offset="100%" stop-color="#030304"/>
</linearGradient>
</defs>

<circle cx="400" cy="310" r="260" fill="url(#haloGold)"/>
<g class="asura-glow">
<circle cx="400" cy="300" r="195" fill="none" stroke="#FFD600" stroke-width="5" stroke-dasharray="18 8" opacity="0.8"/>
<circle cx="400" cy="300" r="178" fill="none" stroke="#FDE047" stroke-width="2" opacity="0.5"/>
<polygon points="400,75 382,112 418,112" fill="#FFD600"/>
<polygon points="210,240 238,220 245,255" fill="#FFD600" opacity="0.8"/>
<polygon points="590,240 562,220 555,255" fill="#FFD600" opacity="0.8"/>
</g>

<g fill="url(#asuraDark)" stroke="#FFD600" stroke-width="1.5" stroke-opacity="0.65">
<path d="M 310 380 L 180 260 L 155 150 L 180 145 L 210 240 L 325 340 Z"/>
<path d="M 490 380 L 620 260 L 645 150 L 620 145 L 590 240 L 475 340 Z"/>
<path d="M 295 430 L 135 370 L 95 275 L 122 268 L 165 345 L 310 395 Z"/>
<path d="M 505 430 L 665 370 L 705 275 L 678 268 L 635 345 L 490 395 Z"/>
<path d="M 295 480 L 160 495 L 115 440 L 138 425 L 180 465 L 305 450 Z"/>
<path d="M 505 480 L 640 495 L 685 440 L 662 425 L 620 465 L 495 450 Z"/>
</g>

<path d="M 265 700 L 295 385 Q 400 340 505 385 L 535 700 Z" fill="url(#asuraDark)" stroke="#FFD600" stroke-width="2" stroke-opacity="0.7"/>

<g fill="url(#asuraDark)" stroke="#FFD600" stroke-width="1.5" stroke-opacity="0.75">
<path d="M 332 230 Q 305 255 315 305 L 348 315 Z"/>
<path d="M 468 230 Q 495 255 485 305 L 452 315 Z"/>
<path d="M 345 215 Q 400 175 455 215 L 448 320 Q 400 350 352 320 Z"/>
<path d="M 355 205 L 375 160 L 400 145 L 425 160 L 445 205 Z" fill="#FFD600" opacity="0.85"/>
</g>

<g class="asura-glow">
<ellipse cx="380" cy="252" rx="9" ry="4" fill="#FFF9C4"/>
<ellipse cx="420" cy="252" rx="9" ry="4" fill="#FFF9C4"/>
<ellipse cx="330" cy="262" rx="6" ry="3" fill="#FFD600"/>
<ellipse cx="470" cy="262" rx="6" ry="3" fill="#FFD600"/>
<path d="M 400 390 L 382 475 L 400 490 L 418 475 Z" fill="#18181b" stroke="#FFD600" stroke-width="2"/>
</g>
</svg>
</div>
<div class="hud-footer">SYSTEM // ASURA SUMMARIZER</div>
"""
    st.markdown(html_asura, unsafe_allow_html=True)
