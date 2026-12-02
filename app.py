
import streamlit as st
import joblib
from pathlib import Path

@st.cache_resource
def load_model():
    folder = Path(__file__).resolve().parent
    model = joblib.load(folder / "jobshield_model.pkl")
    vectorizer = joblib.load(folder / "jobshield_vectorizer.pkl")
    return model, vectorizer
st.set_page_config(
    page_title="JobShield AI",
    page_icon="🛡️",
    layout="wide"
)

# Professional website styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080f20, #17213a);
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

h1, h2, h3 {
    color: #ffffff !important;
}

.hero {
    text-align: center;
    padding: 35px 20px;
    background: linear-gradient(135deg, #17213a, #312e81);
    border: 1px solid #6366f1;
    border-radius: 20px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 48px;
    margin-bottom: 10px;
}

.hero p {
    color: #c7d2fe;
    font-size: 18px;
}

.metric-card {
    background-color: #17213a;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #374151;
    text-align: center;
    margin-bottom: 20px;
}

.metric-card h2 {
    color: #a78bfa !important;
    font-size: 35px;
}

.metric-card p {
    color: #cbd5e1;
}

.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #4f46e5);
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
    padding: 12px;
    font-size: 17px;
    font-weight: bold;
}

.stButton > button:hover {
    background: #6d28d9;
    color: white;
}

.stTextArea textarea {
    background-color: #111827;
    color: white;
    border-radius: 10px;
}

.footer {
    text-align: center;
    color: #94a3b8;
    padding: 25px;
    margin-top: 30px;
    border-top: 1px solid #374151;
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #ffffff !important;
}

[data-testid="stWidgetLabel"] p {
    color: #ffffff !important;
}

[data-testid="stMarkdownContainer"] p {
    color: #ffffff !important;
}

.stTextInput input,
.stTextArea textarea {
    background-color: #111827 !important;
    color: #ffffff !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #94a3b8 !important;
}
[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: #111827 !important;
    color: #ffffff !important;
    border-radius: 8px;
    padding: 10px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #312e81 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background-color: #7c3aed !important;
    color: #ffffff !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:focus-within {
    background-color: #6d28d9 !important;
}</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🛡️ JobShield AI")
    st.caption("Intelligent Job Fraud Detection")

    page = st.radio(
        "Navigation",
        ["🏠 Home", "📊 Model Analytics", "🔒 Safety Tips", "ℹ️ About"]
    )

    st.divider()
    st.success("AI System Ready")
    st.write("Powered by Machine Learning")
    st.caption("Version 1.0")

# Home page
if page == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <h1>🛡️ JobShield AI</h1>
        <h2>Detect Fake Jobs. Protect Your Future.</h2>
        <p>Intelligent job fraud detection using
        Machine Learning and Natural Language Processing.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    metrics = [
        ("97.95%", "Test Accuracy"),
        ("17,880", "Original Job Records"),
        ("3", "ML Models Trained"),
        ("SVM", "Selected Model")
    ]

    for col, (value, label) in zip(
        [col1, col2, col3, col4], metrics
    ):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h2>{value}</h2>
                <p>{label}</p>
            </div>
            """, unsafe_allow_html=True)

    st.subheader("🔍 Analyze Job Posting")

    st.write(
        "Enter the job details below to assess "
        "whether the posting may be fraudulent."
    )

    job_title = st.text_input(
        "Job Title",
        placeholder="Example: Software Developer"
    )

    company = st.text_input(
        "Company Name (Optional)",
        placeholder="Enter company name"
    )

    job_description = st.text_area(
        "Job Description",
        placeholder="Paste the complete job description here...",
        height=220
    )

 
    if st.button("🔍 Analyze Job Posting"):
        if not job_description.strip():
            st.warning("Please enter a job description.")
        else:
            with st.spinner("AI is analyzing the job posting..."):

                model, vectorizer = load_model()

                job_text = job_title + " " + job_description
                cleaned_text = " ".join(job_text.lower().split())

                features = vectorizer.transform([cleaned_text])
                prediction = model.predict(features)[0]

                st.subheader("🛡️ Analysis Result")

                if prediction == 1:
                    st.error("🚨 Potentially Fake Job - High Risk")
                    st.write("This job posting may be fraudulent.")
                    st.warning("Verify the employer before applying or sharing personal information.")

                else:
                    st.success("✅ Likely Genuine Job - Low Risk")
                    st.write("The model did not classify this posting as fraudulent.")
                    st.info("Always verify the employer before applying.")

                st.caption("AI predictions are risk assessments, not guarantees of job authenticity.")


    st.divider()

    st.subheader("⚡ How It Works")

    a, b, c = st.columns(3)

    with a:
        st.markdown("### 📝 Step 1")
        st.write("Enter the job posting details.")

    with b:
        st.markdown("### 🤖 Step 2")
        st.write("AI analyzes the job description.")

    with c:
        st.markdown("### 🛡️ Step 3")
        st.write("Receive a job fraud risk prediction.")


# Analytics page
elif page == "📊 Model Analytics":

    import pandas as pd

    st.title("📊 Model Analytics")
    st.write("Machine Learning Performance Overview")

    st.divider()

    # Performance cards
    metrics = [
        ("97.95%", "Accuracy"),
        ("76.71%", "Precision"),
        ("78.32%", "Recall"),
        ("77.51%", "F1 Score")
    ]

    columns = st.columns(4)

    for col, (value, label) in zip(columns, metrics):
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <h2>{value}</h2>
                <p>{label}</p>
            </div>
            """, unsafe_allow_html=True)

    st.subheader("🏆 Selected Model: Support Vector Machine")

    st.success(
        "SVM achieved the highest F1 score among "
        "the three evaluated models."
    )

    st.divider()

    # Model comparison
    st.subheader("📈 Model Performance Comparison")

    folder = Path(__file__).resolve().parent
    results = pd.read_csv(folder / "model_performance.csv")

    st.dataframe(
        results,
        hide_index=True,
        width='stretch'
    )

    st.bar_chart(
        results.set_index("Model"),
        color=["#A78BFA", "#60A5FA", "#34D399", "#F472B6"],
        stack=False
    )

    st.divider()

    # Saved analytics visualization
    st.subheader("📊 Detailed Model Evaluation")

    st.image(
        str(folder / "JobShield_Model_Analytics.png"),
        width='stretch'
    )

    st.divider()

    # Confusion matrix summary
    st.subheader("🎯 Confusion Matrix Results")

    a, b = st.columns(2)

    with a:
        st.success("Correctly identified genuine jobs: 2,998")
        st.success("Correctly identified fake jobs: 112")

    with b:
        st.error("Fake jobs missed: 31")
        st.warning("Genuine jobs flagged as fake: 34")

    st.divider()

    # Dataset information
    st.subheader("📁 Dataset Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Original Records", "17,880")
    c2.metric("Cleaned Records", "15,872")
    c3.metric("Test Records", "3,175")

    st.caption(
        "Results are based on the project's held-out test split. "
        "The same split was used for model selection, so these "
        "results are not an independent final evaluation."
    )



# Safety page
elif page == "🔒 Safety Tips":

    st.title("🔒 Job Safety Tips")
    st.write("Stay Alert. Stay Informed. Stay Protected.")

    st.divider()

    st.error("🚨 Common Warning Signs of Fake Jobs")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 💰 Financial Red Flags")
        st.write("""
        - Asking for registration fees
        - Unrealistically high salaries
        - Requests for advance payments
        - Asking for bank account details
        """)

    with col2:
        st.markdown("### ⚠️ Suspicious Recruitment")
        st.write("""
        - Job offers without interviews
        - Unprofessional email addresses
        - Unclear job descriptions
        - Pressure to accept immediately
        """)

    st.divider()

    st.subheader("🛡️ How to Protect Yourself")

    st.success("1. Verify the company's official website.")
    st.success("2. Research the employer before applying.")
    st.success("3. Never pay money to secure a job.")
    st.success("4. Avoid sharing OTPs and banking passwords.")
    st.success("5. Apply through trusted recruitment platforms.")
    st.success("6. Confirm the recruiter's official email address.")

    st.divider()

    st.subheader("📋 Job Verification Checklist")

    st.checkbox("I verified the company's official website.")
    st.checkbox("I checked the recruiter's identity.")
    st.checkbox("The salary and job requirements are realistic.")
    st.checkbox("No registration or recruitment fee is required.")
    st.checkbox("I verified the official contact information.")

    st.divider()

    st.subheader("📞 Report Cyber Fraud in India")

    st.info("National Cybercrime Helpline: 1930")

    st.markdown(
        "[Visit National Cyber Crime Reporting Portal]"
        "(https://cybercrime.gov.in/)"
    )

    st.warning(
        "JobShield AI provides risk predictions, "
        "not guaranteed verification. Always conduct "
        "your own research before accepting a job offer."
    )


# About page
elif page == "ℹ️ About":
    st.title("ℹ️ About JobShield AI")

    st.write("""
    JobShield AI is a Machine Learning project designed
    to identify potentially fraudulent job postings
    using Natural Language Processing.

    The system uses TF-IDF feature extraction and a
    Support Vector Machine classification model.
    """)

    st.subheader("Technologies Used")

    st.write("""
    - Python
    - Machine Learning
    - Natural Language Processing
    - Scikit-learn
    - Pandas and NumPy
    - Streamlit
    """)

    st.caption(
        "Predictions are risk assessments, not guarantees "
        "that a job is genuine or fraudulent."
    )

# Footer
st.markdown("""
<div class="footer">
    🛡️ JobShield AI | Machine Learning & NLP
    <br>
    Smarter Job Search. Safer Future.
</div>
""", unsafe_allow_html=True)
