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
    <div class="moon-horizon"></div>
    <div class="hud-footer">SYSTEM // GALACTIC SUMMARIZER</div>
    """, unsafe_allow_html=True)
