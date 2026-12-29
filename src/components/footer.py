import streamlit as st


def footer_home():
    st.html("""
<div style="margin-top:2rem; padding-top:1.15rem; border-top:1px solid rgba(148,163,184,0.14); display:flex; justify-content:center; align-items:center;">
<p style="font-family:'Inter',sans-serif; font-size:0.82rem; font-weight:500; color:#94A3B8; margin:0; letter-spacing:0.01em;">Created by Sidkid</p>
</div>
""")


def footer_dashboard():
    st.html("""
<div style="margin-top:3rem; padding-top:1.1rem; border-top:1px solid #E2E8F0; display:flex; justify-content:center; align-items:center;">
<p style="font-family:'Inter',sans-serif; font-size:0.84rem; font-weight:500; color:#64748B; margin:0; letter-spacing:0.01em;">Created by Sidkid</p>
</div>
""")
