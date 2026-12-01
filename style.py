import streamlit as st

def pasang_tema():
    with open("tema.css", "r", encoding="utf-8") as f:
        css = f.read()
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    html_tema = """
<div class="galaxy-nebula"></div>
<div class="meteor"></div>
<div class="sun-core"></div>
<div class="solar-orbit"><div class="planet-dot"></div></div>
<div class="cosmic-giant-bg">
<svg viewBox="0 0 1200 700" preserveAspectRatio="xMinYMax slice" width="100%" height="100%" xmlns="http://w3.org">
<defs>
<radialGradient id="backSun" cx="46%" cy="22%" r="28%">
<stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
<stop offset="30%" stop-color="#e0f2fe" stop-opacity="0.45"/>
<stop offset="70%" stop-color="#a855f7" stop-opacity="0.12"/>
<stop offset="100%" stop-color="#040406" stop-opacity="0"/>
</radialGradient>
<linearGradient id="armorDark" x1="0%" y1="0%" x2="100%" y2="100%">
<stop offset="0%" stop-color="#18181b"/>
<stop offset="50%" stop-color="#09090b"/>
<stop offset="100%" stop-color="#030304"/>
</linearGradient>
<radialGradient id="purpleGlow" cx="50%" cy="50%" r="50%">
<stop offset="0%" stop-color="#f5d0fe" stop-opacity="1"/>
<stop offset="45%" stop-color="#d946ef" stop-opacity="0.85"/>
<stop offset="100%" stop-color="#701a75" stop-opacity="0"/>
</radialGradient>
</defs>

<rect width="1200" height="700" fill="url(#backSun)"/>

<g opacity="0.55" fill="#27272a">
<polygon points="240,140 252,135 248,150"/>
<polygon points="210,190 225,185 218,202"/>
<polygon points="580,260 595,255 588,270"/>
<polygon points="640,340 652,336 646,348"/>
<circle cx="290" cy="120" r="3"/>
<circle cx="610" cy="210" r="2.5"/>
</g>

<path d="M 0 700 L 0 210 L 125 130 L 185 230 L 210 700 Z" fill="url(#armorDark)" stroke="#3f3f46" stroke-width="1.5"/>
<path d="M 150 700 L 185 260 Q 340 210 510 295 L 560 700 Z" fill="url(#armorDark)"/>
<path d="M 505 320 Q 595 340 615 480 L 560 700 L 490 700 Z" fill="url(#armorDark)" stroke="#52525b" stroke-width="1"/>

<path d="M 550 610 Q 670 570 760 555 L 785 485 L 802 490 L 792 555 L 825 468 L 844 475 L 822 558 L 865 478 L 882 488 L 850 568 L 892 505 L 908 518 L 855 605 Q 760 650 610 680 Z" fill="#121216" stroke="#71717a" stroke-width="1.2"/>

<g class="purple-energy-pulse">
<polygon points="365,350 430,380 415,490 355,440" fill="url(#purpleGlow)" opacity="0.8"/>
<polygon points="220,310 275,345 245,420 205,375" fill="url(#purpleGlow)" opacity="0.65"/>
<polygon points="445,450 485,480 460,580 425,530" fill="url(#purpleGlow)" opacity="0.75"/>
<polygon points="155,390 195,435 170,510 140,460" fill="url(#purpleGlow)" opacity="0.5"/>
<polygon points="730,575 795,565 775,605 715,605" fill="url(#purpleGlow)" opacity="0.7"/>
</g>

<g transform="rotate(14 435 165)">
<path d="M 365 185 L 325 180 L 315 20 L 348 20 L 355 145 L 375 150 Z" fill="#121216" stroke="#a855f7" stroke-width="1"/>
<path d="M 485 205 L 555 185 L 590 25 L 615 32 L 580 210 L 480 245 Z" fill="#18181b" stroke="#e879f9" stroke-width="1.2"/>
<path d="M 375 215 L 375 85 Q 430 40 490 85 L 490 215 Q 430 265 375 215 Z" fill="#141418" stroke="#52525b" stroke-width="1.2"/>
<path d="M 390 130 L 475 130 L 465 215 Q 430 242 398 215 Z" fill="#09090b"/>

<g class="purple-energy-pulse">
<polygon points="325,55 342,60 345,135 328,130" fill="url(#purpleGlow)" opacity="0.85"/>
<polygon points="565,110 582,115 572,185 555,180" fill="url(#purpleGlow)" opacity="0.75"/>
<circle cx="415" cy="148" r="6.5" fill="#fdf4ff"/>
<circle cx="452" cy="152" r="6.5" fill="#fdf4ff"/>
<circle cx="412" cy="176" r="6" fill="#f0abfc"/>
<circle cx="450" cy="180" r="6" fill="#f0abfc"/>
</g>
</g>
</svg>
</div>
<div class="corner-planet"></div>
<div class="hud-footer">SYSTEM // COSMIC SUMMARIZER</div>
"""
    st.markdown(html_tema, unsafe_allow_html=True)
