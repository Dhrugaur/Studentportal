import streamlit as st
import pandas as pd
import re
from datetime import datetime
from database import (
    init_db,
    create_student,
    get_all_students,
    get_student_by_id,
    update_student,
    delete_student
)

# 1. Page Configuration
st.set_page_config(
    page_title="EduCloud Pro | Student Management SaaS",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize database schema
init_db()

EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)+$")

def is_valid_email(email):
    return bool(EMAIL_PATTERN.fullmatch(email.strip()))

# 2. Production Enterprise SaaS CSS Styling
st.markdown("""
<style>
    /* Google Fonts: Inter & Plus Jakarta Sans */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
    
    html, body, [class*="css"], .stMarkdown, .stText, p, span, label, input, button {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    h1, h2, h3, h4, h5, h6, .saas-hero-title {
        font-family: 'Inter', sans-serif !important;
        letter-spacing: -0.03em;
    }

    /* Background App Tone */
    .stApp {
        background-color: #0b0f19;
        color: #f1f5f9;
    }

    /* ═══════════ ENTERPRISE SIDEBAR ═══════════ */
    [data-testid="stSidebar"] {
        background: #090d16 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.07) !important;
        padding-top: 10px;
    }

    /* Brand Header */
    .saas-brand-box {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 14px 16px;
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 14px;
        margin-bottom: 24px;
    }
    .saas-brand-logo {
        background: linear-gradient(135deg, #6366f1 0%, #3b82f6 100%);
        color: white;
        width: 42px;
        height: 42px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.4rem;
        font-weight: 800;
        box-shadow: 0 4px 14px rgba(99, 102, 241, 0.4);
    }
    .saas-brand-text h2 {
        font-size: 1.15rem !important;
        font-weight: 700;
        margin: 0;
        color: #ffffff;
    }
    .saas-brand-badge {
        font-size: 0.68rem;
        background: rgba(99, 102, 241, 0.2);
        color: #a5b4fc;
        padding: 2px 7px;
        border-radius: 6px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* Sidebar Navigation Links */
    [data-testid="stSidebar"] div[role="radiogroup"] > label {
        background: transparent !important;
        border: 1px solid transparent !important;
        border-radius: 10px !important;
        padding: 10px 14px !important;
        margin-bottom: 5px !important;
        color: #94a3b8 !important;
        font-weight: 500 !important;
        font-size: 0.9rem !important;
        transition: all 0.2s ease !important;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
        background: rgba(255, 255, 255, 0.04) !important;
        color: #f8fafc !important;
    }
    /* Active Nav Item */
    [data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"],
    [data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
        background: rgba(99, 102, 241, 0.12) !important;
        border: 1px solid rgba(99, 102, 241, 0.3) !important;
        color: #818cf8 !important;
        font-weight: 600 !important;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] > label input {
        display: none !important;
    }

    /* Sidebar Pro Plan Card */
    .saas-plan-card {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.15) 0%, rgba(59, 130, 246, 0.05) 100%);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 12px;
        padding: 14px;
        margin-top: 30px;
    }

    /* ═══════════ MAIN CONTENT CARDS ═══════════ */
    /* Top Bar */
    .saas-topbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 16px 22px;
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 14px;
        margin-bottom: 24px;
    }
    .saas-topbar-title {
        font-size: 1.35rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
    }
    .saas-badge-live {
        background: rgba(16, 185, 129, 0.15);
        color: #34d399;
        border: 1px solid rgba(16, 185, 129, 0.3);
        padding: 4px 10px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }
    .live-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background-color: #34d399;
        box-shadow: 0 0 8px #34d399;
    }

    /* SaaS Metrics Grid */
    .saas-kpi-card {
        background: rgba(255, 255, 255, 0.025);
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 14px;
        padding: 20px;
        transition: all 0.25s ease;
    }
    .saas-kpi-card:hover {
        border-color: rgba(99, 102, 241, 0.4);
        transform: translateY(-2px);
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.4);
    }
    .saas-kpi-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 12px;
    }
    .saas-kpi-title {
        font-size: 0.8rem;
        font-weight: 600;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }
    .saas-kpi-icon {
        width: 36px;
        height: 36px;
        border-radius: 8px;
        background: rgba(255, 255, 255, 0.05);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.1rem;
    }
    .saas-kpi-val {
        font-size: 2rem;
        font-weight: 800;
        color: #ffffff;
        font-family: 'Inter', sans-serif !important;
    }
    .saas-kpi-trend {
        font-size: 0.78rem;
        color: #34d399;
        display: flex;
        align-items: center;
        gap: 4px;
        margin-top: 6px;
        font-weight: 500;
    }

    /* Forms & Panel Card */
    .saas-panel {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.07);
        border-radius: 16px;
        padding: 24px;
        margin-bottom: 20px;
    }

    /* Inputs Dark Theming */
    div[data-baseweb="input"] input, div[data-baseweb="select"] {
        background-color: rgba(255, 255, 255, 0.04) !important;
        border-color: rgba(255, 255, 255, 0.1) !important;
        color: #ffffff !important;
        border-radius: 10px !important;
    }
    div[data-baseweb="input"]:focus-within {
        border-color: #6366f1 !important;
    }

    /* Refined application shell */
    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(circle at 90% 0%, rgba(99, 102, 241, 0.12), transparent 24rem),
            #f4f7fb;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 1180px;
        padding: 2rem 2.5rem 4rem;
    }
    [data-testid="stSidebar"] {
        background: #111827 !important;
        border-right: 0 !important;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span {
        color: inherit;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] > label {
        background: transparent !important;
        border: 0 !important;
        color: #aab4c5 !important;
        border-radius: 10px !important;
        margin: 3px 4px !important;
    }
    [data-testid="stSidebar"] div[role="radiogroup"] > label[data-checked="true"],
    [data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
        background: #4f46e5 !important;
        color: #ffffff !important;
        box-shadow: 0 8px 18px rgba(79, 70, 229, 0.28);
    }
    .saas-brand-box {
        background: transparent;
        border: 0;
        padding: 10px 8px 18px;
    }
    .saas-brand-logo {
        width: 38px;
        height: 38px;
        border-radius: 12px;
        background: #4f46e5;
        box-shadow: none;
        font-size: 1.1rem;
    }
    .saas-brand-text h2 {
        color: #ffffff;
    }
    .saas-plan-card {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(255, 255, 255, 0.08);
    }
    .saas-topbar {
        background: #ffffff;
        border: 1px solid #e7ecf3;
        border-radius: 16px;
        box-shadow: 0 6px 20px rgba(15, 23, 42, 0.04);
        margin-bottom: 22px;
    }
    .saas-topbar-title {
        color: #172033;
    }
    .saas-kpi-card {
        background: #ffffff;
        border: 1px solid #e7ecf3;
        box-shadow: 0 6px 20px rgba(15, 23, 42, 0.04);
    }
    .saas-kpi-card:hover {
        border-color: #c7d2fe;
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.08);
    }
    .saas-kpi-title {
        color: #64748b;
    }
    .saas-kpi-val {
        color: #172033;
    }
    .saas-kpi-icon {
        background: #eef2ff;
    }
    .saas-badge-live {
        color: #047857;
        background: #ecfdf5;
        border-color: #a7f3d0;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #172033;
    }
    [data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #e7ecf3;
        border-radius: 12px;
        padding: 14px;
    }
    [data-testid="stDataFrame"] {
        border: 1px solid #e7ecf3;
        border-radius: 12px;
        overflow: hidden;
    }
    div[data-baseweb="input"] input,
    div[data-baseweb="select"] > div,
    div[data-baseweb="base-input"] {
        background-color: #ffffff !important;
        border-color: #dbe3ee !important;
        color: #1f2937 !important;
    }
    div[data-baseweb="input"]:focus-within,
    div[data-baseweb="select"]:focus-within {
        border-color: #6366f1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.10);
    }
    [data-testid="stForm"] {
        background: #ffffff;
        border: 1px solid #e7ecf3;
        border-radius: 16px;
        padding: 24px;
    }
    .stButton button {
        border-radius: 10px;
        min-height: 42px;
        font-weight: 700;
        border: 1px solid #dbe3ee;
    }
    .stButton button[kind="primary"] {
        background: #4f46e5;
        border-color: #4f46e5;
    }
</style>
""", unsafe_allow_html=True)

# 3. Sidebar SaaS Navigation
with st.sidebar:
    st.markdown("""
        <div class="saas-brand-box">
            <div class="saas-brand-logo">⚡</div>
            <div class="saas-brand-text">
                <h2>EduCloud</h2>
                <span class="saas-brand-badge">Enterprise Edition</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("<p style='color:#64748b; font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:1px; margin: 0 0 10px 4px;'>Management</p>", unsafe_allow_html=True)
    
    menu = st.radio(
        "Menu",
        [
            "📊 Executive Dashboard",
            "📋 Student Directory",
            "➕ Enroll Student",
            "✏️ Manage & Edit",
            "🗑️ Remove Student"
        ],
        index=0,
        label_visibility="collapsed"
    )

    all_students_data = get_all_students()
    total_count = len(all_students_data)

    st.markdown(f"""
        <div class="saas-plan-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                <span style="font-size:0.8rem; font-weight:700; color:#ffffff;">Pro Organization</span>
                <span style="font-size:0.7rem; background:#22c55e; color:#052e16; font-weight:700; padding:1px 6px; border-radius:4px;">ACTIVE</span>
            </div>
            <p style="font-size:0.75rem; color:#94a3b8; margin:0 0 10px 0;">Tier: Academic Pro • SLA 99.9%</p>
            <div style="font-size:0.75rem; color:#cbd5e1; display:flex; justify-content:space-between;">
                <span>Active Seats:</span>
                <strong style="color:#a5b4fc;">{total_count} / 1,000</strong>
            </div>
        </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════
# SUCCESS MODAL POPUP DIALOG
# ═══════════════════════════════════════════════════════
@st.dialog("🎉 Enrollment Confirmed")
def show_registration_success_modal(student_details):
    st.markdown(f"""
        ### Student Successfully Enrolled!
        Student record is synced to the primary database ledger.
    """)
    st.info(f"""
        - **Full Name:** {student_details['name']}
        - **Institutional Email:** {student_details['email']}
        - **Program/Course:** {student_details['course']}
        - **Initial Evaluation Grade:** {student_details['grade']}
    """)
    
    col_ok, _ = st.columns([1, 1])
    with col_ok:
        if st.button("Close & Continue", use_container_width=True, type="primary"):
            st.rerun()


# ═══════════════════════════════════════════════════════
# TAB 1: EXECUTIVE DASHBOARD
# ═══════════════════════════════════════════════════════
if menu == "📊 Executive Dashboard":
    # Top Action Bar
    st.markdown(f"""
        <div class="saas-topbar">
            <div>
                <h1 class="saas-topbar-title">Institutional Overview</h1>
                <span style="font-size:0.85rem; color:#94a3b8;">Welcome back, Administrator • Data as of {datetime.now().strftime("%B %d, %Y")}</span>
            </div>
            <div class="saas-badge-live">
                <span class="live-dot"></span> System Live & Operational
            </div>
        </div>
    """, unsafe_allow_html=True)

    df_all = get_all_students()
    total_students = len(df_all)

    # SaaS KPI Grid
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(f"""
            <div class="saas-kpi-card">
                <div class="saas-kpi-header">
                    <span class="saas-kpi-title">Enrolled Students</span>
                    <div class="saas-kpi-icon">👥</div>
                </div>
                <div class="saas-kpi-val">{total_students}</div>
                <div class="saas-kpi-trend">↑ 100% cloud sync verified</div>
            </div>
        """, unsafe_allow_html=True)
    with k2:
        top_grade_count = len(df_all[df_all["grade"] == "A"]) if not df_all.empty else 0
        ratio = f"{(top_grade_count/total_students*100):.1f}%" if total_students > 0 else "0%"
        st.markdown(f"""
            <div class="saas-kpi-card">
                <div class="saas-kpi-header">
                    <span class="saas-kpi-title">Honor Roll (Grade A)</span>
                    <div class="saas-kpi-icon">⭐</div>
                </div>
                <div class="saas-kpi-val">{top_grade_count}</div>
                <div class="saas-kpi-trend">↑ {ratio} of student body</div>
            </div>
        """, unsafe_allow_html=True)
    with k3:
        unique_courses = df_all["course"].nunique() if not df_all.empty else 0
        st.markdown(f"""
            <div class="saas-kpi-card">
                <div class="saas-kpi-header">
                    <span class="saas-kpi-title">Departments</span>
                    <div class="saas-kpi-icon">🏛️</div>
                </div>
                <div class="saas-kpi-val">{unique_courses}</div>
                <div class="saas-kpi-trend">Accredited disciplines</div>
            </div>
        """, unsafe_allow_html=True)
    with k4:
        avg_age = f"{df_all['age'].mean():.1f}" if not df_all.empty else "N/A"
        st.markdown(f"""
            <div class="saas-kpi-card">
                <div class="saas-kpi-header">
                    <span class="saas-kpi-title">Cohort Mean Age</span>
                    <div class="saas-kpi-icon">📊</div>
                </div>
                <div class="saas-kpi-val">{avg_age}</div>
                <div class="saas-kpi-trend">Undergraduate standard</div>
            </div>
        """, unsafe_allow_html=True)

    st.write("")
    
    # Analytics Charts Section
    if not df_all.empty:
        c_chart1, c_chart2 = st.columns(2)
        with c_chart1:
            st.markdown("##### 📈 Enrollment by Department")
            course_counts = df_all["course"].value_counts()
            st.bar_chart(course_counts, color="#6366f1")
        with c_chart2:
            st.markdown("##### 🎯 Academic Grade Distribution")
            grade_order = ["A", "B", "C", "D", "F"]
            grade_counts = df_all["grade"].value_counts().reindex(grade_order, fill_value=0)
            st.bar_chart(grade_counts, color="#38bdf8")
    else:
        st.info("💡 No student data available yet. Head over to **Enroll Student** to add records.")


# ═══════════════════════════════════════════════════════
# TAB 2: STUDENT DIRECTORY
# ═══════════════════════════════════════════════════════
elif menu == "📋 Student Directory":
    st.markdown("""
        <div class="saas-topbar">
            <div>
                <h1 class="saas-topbar-title">Student Directory & Registry</h1>
                <span style="font-size:0.85rem; color:#94a3b8;">Search, filter, inspect, and export institutional student records.</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    df_all = get_all_students()
    
    # Advanced Filter Bar
    s_col, c_col, g_col = st.columns([2, 1, 1])
    with s_col:
        search_query = st.text_input("Search records", placeholder="🔍 Search name, email, or department...", label_visibility="collapsed")
    with c_col:
        course_list = ["All Departments"] + (sorted(df_all["course"].dropna().unique().tolist()) if not df_all.empty else [])
        sel_course = st.selectbox("Department", course_list, label_visibility="collapsed")
    with g_col:
        grade_list = ["All Grades", "A", "B", "C", "D", "F"]
        sel_grade = st.selectbox("Grade Band", grade_list, label_visibility="collapsed")

    filtered_df = get_all_students(search_query=search_query)
    if not filtered_df.empty:
        if sel_course != "All Departments":
            filtered_df = filtered_df[filtered_df["course"] == sel_course]
        if sel_grade != "All Grades":
            filtered_df = filtered_df[filtered_df["grade"] == sel_grade]

    if filtered_df.empty:
        st.info("No records matching the filter criteria.")
    else:
        st.caption(f"Showing **{len(filtered_df)}** of **{len(df_all)}** students")
        
        display_df = filtered_df.rename(columns={
            "id": "ID",
            "name": "Student Name",
            "age": "Age",
            "gender": "Gender",
            "email": "Official Email",
            "course": "Department / Major",
            "grade": "Current Grade"
        })

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "ID": st.column_config.NumberColumn(format="#%d", width="small"),
                "Official Email": st.column_config.LinkColumn(display_text=r".*"),
                "Current Grade": st.column_config.TextColumn(width="small")
            }
        )

        csv = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Export Report (CSV)",
            data=csv,
            file_name=f"student_registry_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )


# ═══════════════════════════════════════════════════════
# TAB 3: ENROLL STUDENT (Data preservation on error)
# ═══════════════════════════════════════════════════════
elif menu == "➕ Enroll Student":
    st.markdown("""
        <div class="saas-topbar">
            <div>
                <h1 class="saas-topbar-title">Enroll New Student</h1>
                <span style="font-size:0.85rem; color:#94a3b8;">Input information will be safeguarded automatically if validation fails.</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Initialize State
    if "reg_name" not in st.session_state:
        st.session_state.reg_name = ""
    if "reg_age" not in st.session_state:
        st.session_state.reg_age = 20
    if "reg_gender" not in st.session_state:
        st.session_state.reg_gender = "Male"
    if "reg_email" not in st.session_state:
        st.session_state.reg_email = ""
    if "reg_course" not in st.session_state:
        st.session_state.reg_course = "Computer Science"
    if "reg_grade" not in st.session_state:
        st.session_state.reg_grade = "A"

    def reset_enroll_fields():
        st.session_state.reg_name = ""
        st.session_state.reg_age = 20
        st.session_state.reg_gender = "Male"
        st.session_state.reg_email = ""
        st.session_state.reg_course = "Computer Science"
        st.session_state.reg_grade = "A"

    course_options = [
        "Computer Science", 
        "Information Technology", 
        "Artificial Intelligence",
        "Data Science & ML",
        "Cybersecurity",
        "Business Administration", 
        "Mechanical Engineering",
        "Electrical Engineering"
    ]
    gender_options = ["Male", "Female", "Other", "Prefer not to say"]

    with st.container():
        st.markdown("##### 👤 1. Identity Verification")
        c1, c2, c3 = st.columns(3)
        with c1:
            name = st.text_input("Legal Full Name *", value=st.session_state.reg_name, placeholder="e.g. Jordan Smith")
        with c2:
            age = st.number_input("Age (Years) *", min_value=12, max_value=99, value=st.session_state.reg_age, step=1)
        with c3:
            g_idx = gender_options.index(st.session_state.reg_gender) if st.session_state.reg_gender in gender_options else 0
            gender = st.selectbox("Gender *", gender_options, index=g_idx)

        st.markdown("##### 🎓 2. Academic Assignment & Contact")
        c4, c5, c6 = st.columns(3)
        with c4:
            email = st.text_input("Institutional Email *", value=st.session_state.reg_email, placeholder="jordan.smith@educloud.io")
        with c5:
            c_idx = course_options.index(st.session_state.reg_course) if st.session_state.reg_course in course_options else 0
            course = st.selectbox("Primary Major / Department *", course_options, index=c_idx)
        with c6:
            grade = st.select_slider("Initial Academic Standing *", options=["A", "B", "C", "D", "F"], value=st.session_state.reg_grade)

        # Preserve state
        st.session_state.reg_name = name
        st.session_state.reg_age = age
        st.session_state.reg_gender = gender
        st.session_state.reg_email = email
        st.session_state.reg_course = course
        st.session_state.reg_grade = grade

        st.write("")
        b_col1, b_col2 = st.columns([3, 1])
        with b_col1:
            submit_btn = st.button("🚀 Complete Enrollment", use_container_width=True, type="primary")
        with b_col2:
            clear_btn = st.button("🗑️ Clear Form", use_container_width=True)

        if clear_btn:
            reset_enroll_fields()
            st.toast("Form inputs cleared successfully.", icon="🧹")
            st.rerun()

        if submit_btn:
            if not name.strip():
                st.error("Validation Error: Please provide student's **Legal Full Name**.")
            elif not email.strip():
                st.error("Validation Error: Please provide a valid **Institutional Email**.")
            elif not is_valid_email(email):
                st.error("Validation Error: Invalid email format (must be `user@domain.com`).")
            elif not course.strip():
                st.error("Validation Error: Please select an academic major.")
            else:
                success, msg = create_student(
                    name.strip(), int(age), gender, email.strip().lower(), course.strip(), grade
                )
                if success:
                    st.balloons()
                    show_registration_success_modal({
                        "name": name.strip(),
                        "email": email.strip().lower(),
                        "course": course.strip(),
                        "grade": grade
                    })
                    reset_enroll_fields()
                else:
                    st.error(f"❌ {msg}")


# ═══════════════════════════════════════════════════════
# TAB 4: MANAGE & EDIT
# ═══════════════════════════════════════════════════════
elif menu == "✏️ Manage & Edit":
    st.markdown("""
        <div class="saas-topbar">
            <div>
                <h1 class="saas-topbar-title">Student Profile Management</h1>
                <span style="font-size:0.85rem; color:#94a3b8;">Modify student credentials, contact info, and academic standings.</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    df_all = get_all_students()
    if df_all.empty:
        st.info("No active records found to modify.")
    else:
        options = {f"#{row['id']} — {row['name']} ({row['course']})": row["id"] for _, row in df_all.iterrows()}
        selected_label = st.selectbox("Select Target Student Record", list(options.keys()))
        selected_id = options[selected_label]

        student = get_student_by_id(selected_id)
        if student:
            with st.form("saas_edit_form"):
                st.markdown(f"**Editing Profile ID: `#{student['id']}`**")
                
                col1, col2 = st.columns(2)
                with col1:
                    u_name = st.text_input("Legal Full Name *", value=student["name"])
                    u_age = st.number_input("Age *", min_value=12, max_value=99, value=student["age"], step=1)
                    gender_opts = ["Male", "Female", "Other", "Prefer not to say"]
                    g_idx = gender_opts.index(student["gender"]) if student["gender"] in gender_opts else 0
                    u_gender = st.selectbox("Gender *", gender_opts, index=g_idx)
                
                with col2:
                    u_email = st.text_input("Institutional Email *", value=student["email"])
                    u_course = st.text_input("Major / Department *", value=student["course"])
                    grade_opts = ["A", "B", "C", "D", "F"]
                    gr_idx = grade_opts.index(student["grade"]) if student["grade"] in grade_opts else 0
                    u_grade = st.selectbox("Academic Standing (Grade) *", grade_opts, index=gr_idx)

                st.write("")
                save_btn = st.form_submit_button("💾 Save Profile Updates", use_container_width=True, type="primary")

                if save_btn:
                    if not u_name.strip() or not u_email.strip() or not u_course.strip():
                        st.error("Validation Error: Required fields cannot be empty.")
                    elif not is_valid_email(u_email):
                        st.error("Validation Error: Invalid email format.")
                    else:
                        success, msg = update_student(
                            selected_id,
                            u_name.strip(),
                            int(u_age),
                            u_gender,
                            u_email.strip().lower(),
                            u_course.strip(),
                            u_grade
                        )
                        if success:
                            st.success(f"✅ {msg}")
                            st.rerun()
                        else:
                            st.error(f"❌ {msg}")


# ═══════════════════════════════════════════════════════
# TAB 5: EXPEL / DELETE
# ═══════════════════════════════════════════════════════
elif menu == "🗑️ Remove Student":
    st.markdown("""
        <div class="saas-topbar" style="border-color: rgba(239, 68, 68, 0.3);">
            <div>
                <h1 class="saas-topbar-title" style="color:#ef4444 !important;">Expel / Remove Student Record</h1>
                <span style="font-size:0.85rem; color:#fca5a5;">Critical Operation: Permanent deletion from the institutional database.</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    df_all = get_all_students()
    if df_all.empty:
        st.info("No records available to delete.")
    else:
        options = {f"#{row['id']} — {row['name']} ({row['email']})": row["id"] for _, row in df_all.iterrows()}
        selected_label = st.selectbox("Select Target Record for Deletion", list(options.keys()))
        selected_id = options[selected_label]
        student = get_student_by_id(selected_id)

        if student:
            st.write("")
            with st.container():
                st.error("⚠️ **Security Warning:** This action cannot be revoked. Confirm record details before deletion:")
                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Student ID", f"#{student['id']}")
                c2.metric("Name", student["name"])
                c3.metric("Major", student["course"])
                c4.metric("Grade", student["grade"])

            st.write("")
            col_del, col_cancel = st.columns([1, 1])
            with col_del:
                if st.button("🚨 Confirm Permanent Removal", use_container_width=True, type="primary"):
                    success, msg = delete_student(selected_id)
                    if success:
                        st.success(f"🗑️ {msg}")
                        st.rerun()
                    else:
                        st.error(f"❌ {msg}")
            with col_cancel:
                if st.button("Cancel & Abort", use_container_width=True):
                    st.info("Operation safely aborted.")
