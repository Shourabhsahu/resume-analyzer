import streamlit as st
from src.extractor import extract_text
from src.nlp_pipeline import analyze_resume
from src.ats_scorer import calculate_ats_score
from src.llm_advisor import get_suggestions

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📋", layout="wide")

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460); }
    .main-title { text-align: center; color: #fff; font-size: 2.5rem; }
    .sub-title { text-align: center; color: #e94560; font-size: 1rem; margin-bottom: 2rem; }
    .metric-card {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 14px;
        padding: 1.2rem;
        text-align: center;
    }
    .score-big { font-size: 3rem; font-weight: 800; }
    .grade-A { color: #10b981; } .grade-B { color: #3b82f6; }
    .grade-C { color: #f59e0b; } .grade-D { color: #f97316; }
    .grade-F { color: #ef4444; }
    .skill-tag {
        display: inline-block; background: rgba(99,102,241,0.25);
        color: #a5b4fc; padding: 4px 12px; border-radius: 20px;
        margin: 3px; font-size: 0.85rem;
    }
    .soft-tag {
        display: inline-block; background: rgba(16,185,129,0.2);
        color: #6ee7b7; padding: 4px 12px; border-radius: 20px;
        margin: 3px; font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-title">📋 AI Resume Analyzer</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Get your ATS score + AI-powered improvement suggestions</p>', unsafe_allow_html=True)

uploaded = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"], key="resume")

if uploaded:
    with st.spinner("Analyzing resume..."):
        try:
            text = extract_text(uploaded, uploaded.name)
            analysis = analyze_resume(text)
            ats = calculate_ats_score(analysis)
        except Exception as e:
            st.error(f"Error: {e}")
            st.stop()

    grade_class = f"grade-{ats['grade']}"

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""<div class="metric-card">
            <div>ATS Score</div>
            <div class="score-big {grade_class}">{ats['score']}</div>
            <div>/100</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""<div class="metric-card">
            <div>Grade</div>
            <div class="score-big {grade_class}">{ats['grade']}</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown(f"""<div class="metric-card">
            <div>Words</div>
            <div class="score-big" style="color:#a78bfa">{analysis['word_count']}</div>
        </div>""", unsafe_allow_html=True)

    st.divider()

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("📊 Score Breakdown")
        for category, value in ats["breakdown"].items():
            label = category.replace("_", " ").title()
            st.progress(min(value / 35, 1.0), text=f"{label}: {value}")

        st.subheader("🔍 Sections Detected")
        for section, found in analysis["sections"].items():
            icon = "✅" if found else "❌"
            st.write(f"{icon} {section.title()}")

    with col_right:
        st.subheader("💻 Technical Skills")
        if analysis["skills"]["technical"]:
            tags = "".join(f'<span class="skill-tag">{s}</span>' for s in analysis["skills"]["technical"])
            st.markdown(tags, unsafe_allow_html=True)
        else:
            st.info("No technical skills detected")

        st.subheader("🤝 Soft Skills")
        if analysis["skills"]["soft"]:
            tags = "".join(f'<span class="soft-tag">{s}</span>' for s in analysis["skills"]["soft"])
            st.markdown(tags, unsafe_allow_html=True)
        else:
            st.info("No soft skills detected")

        st.subheader("📈 Quick Stats")
        st.write(f"**Action Verbs:** {analysis['action_verbs_count']}")
        st.write(f"**Quantified Results:** {'✅ Yes' if analysis['has_metrics'] else '❌ No'}")
        st.write(f"**Email:** {', '.join(analysis['emails']) if analysis['emails'] else 'Not found'}")
        st.write(f"**Links:** {len(analysis['links'])} found")

    st.divider()
    st.subheader("🤖 AI Improvement Suggestions")

    if st.button("Generate AI Suggestions", type="primary"):
        with st.spinner("Getting AI suggestions..."):
            try:
                suggestions = get_suggestions(analysis, ats, text)
                st.markdown(suggestions)
            except Exception as e:
                st.error(f"LLM Error: {e}")
                st.info("Make sure OPENAI_API_KEY is set in .env")
