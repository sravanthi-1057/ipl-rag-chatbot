import os
import streamlit as st
from graph.graph_builder import graph

# -------------------------------------------------------
# Page Config
# -------------------------------------------------------

st.set_page_config(
    page_title="IPL Multimodal RAG",
    page_icon="🏏",
    layout="wide"
)

# -------------------------------------------------------
# CSS
# -------------------------------------------------------

st.markdown("""
<style>

/* ============================= */
/* Force Entire App White */
/* ============================= */

html,
body,
.stApp,
.main,
.block-container{
    background:#FFFFFF !important;
    color:#000000 !important;
}

/* Remove black top header */
header[data-testid="stHeader"]{
    background:#FFFFFF !important;
}

/* Remove toolbar background */
div[data-testid="stToolbar"]{
    background:#FFFFFF !important;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:#FFFFFF !important;
    border-right:1px solid #DDDDDD;
}

/* Upload Button */
[data-testid="stFileUploaderDropzone"]{
    background:#FFFFFF !important;
    border:2px dashed #CFCFCF !important;
}

[data-testid="stFileUploaderDropzone"] *{
    color:#000000 !important;
}

/* Uploaded filename */
[data-testid="stFileUploaderFile"]{
    background:#FFFFFF !important;
    border:1px solid #DDDDDD;
    color:#000000 !important;
}

[data-testid="stFileUploaderFile"] *{
    background:#FFFFFF !important;
    color:#000000 !important;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"]{
    background:#FFFFFF !important;
}

.stSelectbox div{
    color:#000000 !important;
}

/* Text Area */
.stTextArea textarea{
    background:#FFFFFF !important;
    color:#000000 !important;
    border:1px solid #CCCCCC !important;
}

/* Buttons */
.stButton button{
    background:#FFFFFF !important;
    color:#000000 !important;
    border:1px solid #BBBBBB !important;
}

.stButton button:hover{
    background:#F3F3F3 !important;
}

/* Success Message */
[data-testid="stAlert"]{
    background:#FFFFFF !important;
    color:#000000 !important;
}

/* Expanders */
details{
    background:#FFFFFF !important;
}

/* Remove dark focus outline */
*:focus{
    box-shadow:none !important;
}

/* ========================= */
/* Chat History Buttons */
/* ========================= */

.stButton > button {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #CCCCCC !important;
}

/* History buttons */
.stButton > button p,
.stButton > button span,
.stButton > button div {
    color: #000000 !important;
}

/* ========================= */
/* Text Area */
/* ========================= */

.stTextArea textarea {
    background: #FFFFFF !important;
    color: #000000 !important;
    caret-color: #000000 !important;
    border: 1px solid #CCCCCC !important;
}

.stTextArea label {
    color: #000000 !important;
}

/* Placeholder text */
.stTextArea textarea::placeholder {
    color: #777777 !important;
}

/* ========================= */
/* Select PDF */
/* ========================= */

.stSelectbox label {
    color: #000000 !important;
}

.stSelectbox div[data-baseweb="select"] {
    background: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #CCCCCC !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #000000 !important;
    background: #FFFFFF !important;
}

/* ========================= */
/* Upload Button */
/* ========================= */

[data-testid="stFileUploaderDropzone"] {
    background: #FFFFFF !important;
    border: 2px dashed #BBBBBB !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: #000000 !important;
    background: #FFFFFF !important;
}

/* Uploaded file card */
[data-testid="stFileUploaderFile"] {
    background: #FFFFFF !important;
}

[data-testid="stFileUploaderFile"] * {
    color: #000000 !important;
    background: #FFFFFF !important;
}

/* Browse files button */
button[kind="secondary"] {
    background: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #CCCCCC !important;
}

button[kind="secondary"] * {
    color: #000000 !important;
}

/* ========================= */
/* All Labels */
/* ========================= */

label,
span,
p,
h1,
h2,
h3,
h4,
h5,
h6 {
    color: #000000 !important;
}
.answer-box{
    border:1px solid black;
    border-radius:8px;
    padding:18px;
    margin-top:10px;
    margin-bottom:20px;
    background:white;
}

.source-box{
    border:1px solid black;
    border-radius:8px;
    padding:18px;
    margin-top:10px;
    margin-bottom:25px;
    background:white;
}
/* ========================= */
/* History Expander */
/* ========================= */

details {
    background: #FFFFFF !important;
    border: 1px solid #CCCCCC !important;
    border-radius: 8px;
}

details summary {
    background: #FFFFFF !important;
    color: #000000 !important;
}

details summary p,
details summary span,
details summary div {
    color: #000000 !important;
}

details > div {
    background: #FFFFFF !important;
    color: #000000 !important;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------
# Upload Folder
# -------------------------------------------------------

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

# -------------------------------------------------------
# Session State
# -------------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "current_question" not in st.session_state:
    st.session_state.current_question = ""

if "current_answer" not in st.session_state:
    st.session_state.current_answer = ""

if "current_sources" not in st.session_state:
    st.session_state.current_sources = []

if "show_history" not in st.session_state:
    st.session_state.show_history = False

# -------------------------------------------------------
# Sidebar
# -------------------------------------------------------

with st.sidebar:

    st.title("🏏 IPL Documents")

    st.markdown("---")

    uploaded_files = st.file_uploader(
        "Upload IPL PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        for pdf in uploaded_files:

            path = os.path.join(
                UPLOAD_FOLDER,
                pdf.name
            )

            with open(path, "wb") as f:
                f.write(pdf.getbuffer())

        st.success("PDF uploaded successfully.")

    st.markdown("---")

    #st.subheader("Uploaded PDFs")

    pdf_files = sorted(os.listdir(UPLOAD_FOLDER))

    if len(pdf_files) == 0:

        st.info("No PDFs uploaded.")

    else:

        selected_pdf = st.selectbox(
            "Select PDF",
            pdf_files
        )

        if st.button(
            "🗑 Delete PDF",
            use_container_width=True
        ):

            os.remove(
                os.path.join(
                    UPLOAD_FOLDER,
                    selected_pdf
                )
            )

            st.success(
                f"{selected_pdf} deleted successfully."
            )

            st.rerun()



# -------------------------------------------------------
# Main Area
# -------------------------------------------------------
col1, col2 = st.columns([9, 1])

with col1:
    st.title("🏏 IPL Multimodal RAG Chatbot")

with col2:
    st.write("")
    st.write("")
    if st.button(" History"):
        st.session_state.show_history = True
        st.rerun()

st.write("Ask questions from your IPL knowledge base.")
if st.session_state.show_history:

    st.header(" Chat History")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ Back"):
            st.session_state.show_history = False
            st.rerun()

    with col2:
        if st.button("🗑 Clear Chat"):
            st.session_state.history = []

            # Optional: clear current chat too
            st.session_state.current_question = ""
            st.session_state.current_answer = ""
            st.session_state.current_sources = []

            # Stay on the History page
            st.session_state.show_history = True

            st.rerun()

       
    st.divider()

    if not st.session_state.history:
        st.info("No previous chats.")

    else:

        for chat in reversed(st.session_state.history):

            with st.expander(chat["question"]):

                st.markdown("### Answer")

                st.write(chat["answer"])

    st.stop()

st.markdown("""

### Example Questions

- Highest IPL team score?

- Who captains CSK?

- Most wickets in IPL history?

- Compare Kohli and Rohit.

""")
# -------------------------------------------------------
# Display Current Question
# -------------------------------------------------------
if st.session_state.current_answer:


    st.subheader("💬 Answer")

    st.markdown(
        f"""
        <div class="answer-box">
        {st.session_state.current_answer}
        </div>
        """,
        unsafe_allow_html=True
    )

# -------------------------------------------------------
# Sources
# -------------------------------------------------------

if st.session_state.current_sources:
    st.subheader("📄 Source")

    doc = st.session_state.current_sources[0]

    pdf_name = os.path.basename(
        doc.metadata.get("source", "Unknown")
    )

    page = doc.metadata.get("page", None)

    if page is not None:

        st.markdown(
            f"""
            <div class="source-box">
            <b>PDF :</b> {pdf_name}<br><br>
            <b>Page :</b> {page+1}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class="source-box">
            <b>PDF :</b> {pdf_name}
            </div>
            """,
            unsafe_allow_html=True
        )

question = st.text_area(
    "Ask your question",
    height=120,
    placeholder="Example: Who scored the highest individual IPL score?"
)

ask = st.button(
    "🚀 Ask",
    use_container_width=False
)
# -------------------------------------------------------
# Ask Question
# -------------------------------------------------------

if ask:

    if question.strip() == "":

        st.warning("Please enter a question.")

    else:

        with st.spinner("Searching IPL knowledge base..."):

            result = graph.invoke(
                {
                    "question": question
                }
            )
        # Save current response
        st.session_state.current_question = question
        st.session_state.current_answer = result.get("answer", "")
        st.session_state.current_sources = result.get("documents", [])

        # Save into history
        st.session_state.history.append(
            {
                "question": question,
                "answer": result.get("answer", ""),
                "sources": result.get("documents", [])
            }
        )
        st.rerun()