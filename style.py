import streamlit as st

def pasang_tema():
    with open("tema.css", "r", encoding="utf-8") as f:
        css = f.read()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    html_tatasurya = """
<div class="solar-canvas">
<svg viewBox="0 0 1200 700" preserveAspectRatio="xMidYMid slice" width="100%" height="100%" xmlns="http://w3.org">
<defs>
<radialGradient id="sunTop" cx="50%" cy="0%" r="55%">
<stop offset="0%" stop-color="#FFFBEB"/>
<stop offset="28%" stop-color="#FFD600"/>
<stop offset="65%" stop-color="#EA580C" stop-opacity="0.8"/>
<stop offset="100%" stop-color="#030305" stop-opacity="0"/>
</radialGradient>
<radialGradient id="jupiterGrad" cx="35%" cy="35%" r="65%">
<stop offset="0%" stop-color="#FED7AA"/>
<stop offset="50%" stop-color="#EA580C"/>
<stop offset="100%" stop-color="#431407"/>
</radialGradient>
<radialGradient id="saturnGrad" cx="35%" cy="35%" r="65%">
<stop offset="0%" stop-color="#FDE68A"/>
<stop offset="55%" stop-color="#B45309"/>
<stop offset="100%" stop-color="#271300"/>
</radialGradient>
<radialGradient id="uranusGrad" cx="35%" cy="35%" r="65%">
<stop offset="0%" stop-color="#E0F2FE"/>
<stop offset="60%" stop-color="#38BDF8"/>
<stop offset="100%" stop-color="#0C4A6E"/>
</radialGradient>
<radialGradient id="neptuneGrad" cx="35%" cy="35%" r="65%">
<stop offset="0%" stop-color="#DDD6FE"/>
<stop offset="60%" stop-color="#7C3AED"/>
<stop offset="100%" stop-color="#2E1065"/>
</radialGradient>
</defs>

<ellipse cx="600" cy="-10" rx="340" ry="110" fill="url(#sunTop)"/>
<ellipse cx="600" cy="-25" rx="220" ry="75" fill="#FFF9C4" opacity="0.85"/>

<g fill="none" stroke="#FFD600" stroke-opacity="0.22" stroke-width="1">
<ellipse cx="600" cy="0" rx="280" ry="150"/>
<ellipse cx="600" cy="0" rx="390" ry="240"/>
<ellipse cx="600" cy="0" rx="510" ry="340"/>
<ellipse cx="600" cy="0" rx="640" ry="450"/>
<ellipse cx="600" cy="0" rx="780" ry="560"/>
<ellipse cx="600" cy="0" rx="920" ry="670"/>
</g>

<g class="anim-sabuk" fill="none" stroke="#FDE047" stroke-opacity="0.55">
<ellipse cx="600" cy="20" rx="330" ry="200" stroke-width="5" stroke-dasharray="3 7 1 5"/>
<ellipse cx="600" cy="20" rx="342" ry="210" stroke-width="3" stroke-dasharray="2 9 4 6"/>
<ellipse cx="600" cy="40" rx="850" ry="615" stroke-width="6" stroke-dasharray="4 8 2 6"/>
</g>

<g class="anim-planet-1">
<circle cx="910" cy="145" r="7" fill="#A8A29E"/>
<circle cx="945" cy="195" r="10" fill="#FBBF24"/>
<circle cx="985" cy="255" r="11" fill="#3B82F6"/>
<circle cx="1015" cy="315" r="8" fill="#EF4444"/>
</g>

<g class="anim-planet-2">
<circle cx="1030" cy="395" r="34" fill="url(#jupiterGrad)"/>
<ellipse cx="1030" cy="395" rx="48" ry="11" fill="none" stroke="#FDBA74" stroke-width="1.5" opacity="0.45" transform="rotate(-15 1030 395)"/>
</g>

<g class="anim-planet-3">
<circle cx="975" cy="500" r="24" fill="url(#saturnGrad)"/>
<ellipse cx="975" cy="500" rx="54" ry="14" fill="none" stroke="#FDE047" stroke-width="3.5" opacity="0.7" transform="rotate(24 975 500)"/>
<ellipse cx="975" cy="500" rx="44" ry="10" fill="none" stroke="#FEF08A" stroke-width="1.5" opacity="0.5" transform="rotate(24 975 500)"/>
</g>

<g class="anim-planet-4">
<circle cx="190" cy="470" r="19" fill="url(#uranusGrad)"/>
<ellipse cx="190" cy="470" rx="38" ry="9" fill="none" stroke="#BAE6FD" stroke-width="2" opacity="0.65" transform="rotate(-18 190 470)"/>
<circle cx="135" cy="565" r="15" fill="url(#neptuneGrad)"/>
<ellipse cx="135" cy="565" rx="28" ry="7" fill="none" stroke="#C4B5FD" stroke-width="1.5" opacity="0.55" transform="rotate(28 135 565)"/>
</g>

<g fill="#FFF9C4">
<circle class="bintang-kelip" cx="150" cy="160" r="2.2" style="animation-delay: 0s;"/>
<circle class="bintang-kelip" cx="270" cy="280" r="1.8" style="animation-delay: 0.7s;"/>
<circle class="bintang-kelip" cx="420" cy="140" r="2" style="animation-delay: 1.4s;"/>
<circle class="bintang-kelip" cx="790" cy="120" r="2.5" style="animation-delay: 0.4s;"/>
<circle class="bintang-kelip" cx="850" cy="310" r="1.8" style="animation-delay: 1.9s;"/>
<circle class="bintang-kelip" cx="240" cy="390" r="2.4" style="animation-delay: 1.1s;"/>
<circle class="bintang-kelip" cx="1090" cy="220" r="2.1" style="animation-delay: 2.3s;"/>
</g>
</svg>
</div>
<div class="moon-horizon"></div>
<div class="hud-footer">SYSTEM // GALACTIC SUMMARIZER</div>
"""
    st.markdown(html_tatasurya, unsafe_allow_html=True)
