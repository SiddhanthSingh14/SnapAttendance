import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home


_CHECK_TEAL = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" '
    'fill="none" stroke="#0F766E" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;">'
    '<polyline points="20 6 9 17 4 12"/></svg>'
)

_CHECK_SLATE = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" '
    'fill="none" stroke="#334155" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" style="flex-shrink:0;">'
    '<polyline points="20 6 9 17 4 12"/></svg>'
)

_STUDENT_HEADER = """
<div class="snap-card-top">
    <div style="width:44px; height:44px; border-radius:11px; background:#F0FDFA; border:1px solid #CCFBF1; display:flex; align-items:center; justify-content:center;">
        <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0F766E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M22 10v6M2 10l10-5 10 5-10 5z"/>
            <path d="M6 12v5c3 3 9 3 12 0v-5"/>
        </svg>
    </div>
    <span class="snap-role-tag snap-role-student">For Students</span>
</div>
"""

_TEACHER_HEADER = """
<div class="snap-card-top">
    <div style="width:44px; height:44px; border-radius:11px; background:#F1F5F9; border:1px solid #E2E8F0; display:flex; align-items:center; justify-content:center;">
        <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1E293B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <rect x="3" y="4" width="18" height="12" rx="2"/>
            <path d="M8 20h8M12 16v4"/>
            <path d="M7 9h4M7 12h7"/>
        </svg>
    </div>
    <span class="snap-role-tag snap-role-teacher">For Faculty</span>
</div>
"""

_STUDENT_FEATURES = f"""
<p class="snap-portal-desc">Check in with biometrics, enroll in courses, and stay on top of your attendance.</p>
<ul class="snap-check-list">
    <li>{_CHECK_TEAL}<span>Instant FaceID login &amp; optional voice setup</span></li>
    <li>{_CHECK_TEAL}<span>Enroll via subject code or shared QR link</span></li>
    <li>{_CHECK_TEAL}<span>Track real-time totals per subject</span></li>
</ul>
"""

_TEACHER_FEATURES = f"""
<p class="snap-portal-desc">Run faster roll calls, manage rosters, and review verified session records.</p>
<ul class="snap-check-list">
    <li>{_CHECK_SLATE}<span>Create subjects &amp; share QR join links</span></li>
    <li>{_CHECK_SLATE}<span>Scan classroom photos or voice recordings</span></li>
    <li>{_CHECK_SLATE}<span>Review &amp; save attendance logs instantly</span></li>
</ul>
"""

_HOW_IT_WORKS = """
<div class="snap-steps-wrap">
    <div class="snap-steps-grid">
        <div class="snap-step">
            <p class="snap-step-title"><span class="snap-step-num">01</span> &middot; Register Biometrics</p>
            <p class="snap-step-desc">One-time face &amp; voice embedding setup.</p>
        </div>
        <div class="snap-step">
            <p class="snap-step-title"><span class="snap-step-num">02</span> &middot; Capture Class</p>
            <p class="snap-step-desc">Mark attendance via group photo or voice clip.</p>
        </div>
        <div class="snap-step">
            <p class="snap-step-title"><span class="snap-step-num">03</span> &middot; Instant Sync</p>
            <p class="snap-step-desc">Verified logs stored securely in real time.</p>
        </div>
    </div>
</div>
"""


def home_screen():
    header_home()
    style_background_home()
    style_base_layout()

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.html(_STUDENT_HEADER)
        st.header("I'm Student")
        st.html(_STUDENT_FEATURES)
        if st.button('Student Portal', type='primary', icon=':material/arrow_outward:', icon_position='right', width='stretch'):
            st.session_state['login_type'] = 'student'
            st.rerun()

    with col2:
        st.html(_TEACHER_HEADER)
        st.header("I'm Teacher")
        st.html(_TEACHER_FEATURES)
        if st.button('Teacher Portal', type='primary', icon=':material/arrow_outward:', icon_position='right', width='stretch'):
            st.session_state['login_type'] = 'teacher'
            st.rerun()

    st.html(_HOW_IT_WORKS)
    footer_home()
