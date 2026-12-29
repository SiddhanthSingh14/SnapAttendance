import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:#FFFFFF; border:1px solid #E2E8F0; border-left:3px solid #0F766E; padding:20px 22px; border-radius:14px; margin-bottom:12px; box-shadow:0 1px 3px rgba(15,23,42,0.04);">
            <div style="display:flex; align-items:flex-start; justify-content:space-between; gap:12px; flex-wrap:wrap;">
                <h3 style="margin:0; color:#0F172A; font-family:'Plus Jakarta Sans','Inter',sans-serif; font-size:1.2rem; font-weight:700; letter-spacing:-0.02em; line-height:1.25;">{name}</h3>
                <span style="background:#F1F5F9; color:#0F766E; border:1px solid #E2E8F0; font-family:'JetBrains Mono',monospace; font-size:0.78rem; font-weight:600; padding:3px 9px; border-radius:6px; letter-spacing:0.02em;">{code}</span>
            </div>
            <p style="color:#64748B; font-family:'Inter',sans-serif; font-size:0.88rem; font-weight:500; margin:6px 0 14px 0;">Section {section}</p>
    """

    if stats:
        html += '<div style="display:flex; gap:8px; flex-wrap:wrap;">'
        for icon, label, value in stats:
            html += (
                f'<div style="background:#F8FAFC; border:1px solid #E2E8F0; color:#475569; '
                f'padding:5px 11px; border-radius:8px; font-size:0.84rem; font-family:\'Inter\',sans-serif; '
                f'display:inline-flex; align-items:center; gap:5px;">'
                f'<span>{icon}</span>'
                f'<b style="color:#0F172A; font-weight:600; font-variant-numeric:tabular-nums;">{value}</b>'
                f'<span>{label}</span>'
                f'</div>'
            )
        html += '</div>'

    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
