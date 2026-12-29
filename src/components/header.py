import streamlit as st


_MARK_DARK_BG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="44" height="44" viewBox="0 0 64 64" fill="none">'
    '<rect width="64" height="64" rx="14" fill="#1E293B" stroke="#334155" stroke-width="2"/>'
    '<path d="M18 25V20a4 4 0 0 1 4-4h5M37 16h5a4 4 0 0 1 4 4v5M46 39v5a4 4 0 0 1-4 4h-5M27 48h-5a4 4 0 0 1-4-4v-5" stroke="#2DD4BF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M24 32.5l5.5 5.5L41 26" stroke="#F8FAFC" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
    '</svg>'
)

_MARK_LIGHT_BG = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 64 64" fill="none">'
    '<rect width="64" height="64" rx="14" fill="#0F172A"/>'
    '<path d="M18 25V20a4 4 0 0 1 4-4h5M37 16h5a4 4 0 0 1 4 4v5M46 39v5a4 4 0 0 1-4 4h-5M27 48h-5a4 4 0 0 1-4-4v-5" stroke="#2DD4BF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M24 32.5l5.5 5.5L41 26" stroke="#F8FAFC" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
    '</svg>'
)


def header_home():
    st.html(f"""
<div style="display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; margin-bottom:2rem; margin-top:0.25rem;">
<div style="display:inline-flex; align-items:center; gap:8px; padding:5px 14px; border-radius:999px; border:1px solid rgba(45,212,191,0.30); background:rgba(15,118,110,0.14); color:#5EEAD4; font-family:'Inter',sans-serif; font-size:0.78rem; font-weight:600; letter-spacing:0.02em; margin-bottom:1.35rem;">
<span style="width:6px; height:6px; border-radius:999px; background:#2DD4BF; display:inline-block;"></span>
Face &amp; Voice Biometric Attendance
</div>
<div style="display:inline-flex; align-items:center; gap:11px; margin-bottom:1.1rem;">
{_MARK_DARK_BG}
<span style="font-family:'Plus Jakarta Sans','Inter',sans-serif; font-size:1.75rem; font-weight:800; letter-spacing:-0.03em; color:#F8FAFC; line-height:1;">SNAP</span>
</div>
<h1 style="font-family:'Plus Jakarta Sans','Inter',sans-serif; font-size:clamp(2rem, 4.2vw, 2.95rem) !important; font-weight:800 !important; letter-spacing:-0.035em !important; color:#F8FAFC !important; line-height:1.1 !important; margin:0 0 0.75rem 0 !important; max-width:680px;">Attendance in seconds, not minutes.</h1>
<p style="font-family:'Inter',sans-serif; font-size:1.02rem; font-weight:400; color:#94A3B8; margin:0; max-width:560px; line-height:1.55;">One workspace for students and faculty to verify classroom attendance effortlessly.</p>
</div>
""")


def header_dashboard():
    st.html(f"""
<div style="display:flex; align-items:center; justify-content:flex-start; gap:12px;">
<div style="flex-shrink:0;">{_MARK_LIGHT_BG}</div>
<div style="display:flex; flex-direction:column;">
<span style="font-family:'Plus Jakarta Sans','Inter',sans-serif; font-size:1.45rem; font-weight:800; letter-spacing:-0.03em; color:#0F172A; line-height:1.05;">SNAP</span>
<span style="font-family:'Inter',sans-serif; font-size:0.75rem; font-weight:500; color:#64748B; letter-spacing:0.04em; text-transform:uppercase; margin-top:2px;">Attendance</span>
</div>
</div>
""")
