
import json
import os
import html
import streamlit as st

# ==========================================
# 1. Load Settings
# ==========================================

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)

st.set_page_config(
    page_title="Baseer | بصير",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. Baseer Dark Theme
# ==========================================

st.markdown("""
<style>
    /* Main background */

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    [data-testid="stHeader"],
    [data-testid="stBottom"],
    [data-testid="stBottomBlockContainer"] {
        background-color: #172328 !important;
    }

    /* Sidebar */

    [data-testid="stSidebar"],
    [data-testid="stSidebarContent"] {
        background-color: #20363A !important;
    }

    [data-testid="stSidebar"] {
        border-right: 1px solid #345257;
    }

    /* Branding */

    .baseer-brand {
        display: flex;
        align-items: center;
        gap: 14px;
        margin-bottom: 22px;
    }

    .baseer-brand svg {
        color: #76D9C3;
        flex-shrink: 0;
    }

    .baseer-name {
        font-size: 38px;
        font-weight: 750;
        color: #FFFFFF;
        line-height: 1.25;
        letter-spacing: -0.5px;
    }

    /* Welcome */

    .baseer-welcome {
        color: #FFFFFF;
        font-size: 16px;
        font-weight: 500;
        margin-bottom: 7px;
    }

    .baseer-description {
        color: #A8BABD;
        font-size: 14px;
        font-weight: 400;
        line-height: 1.7;
        margin-bottom: 17px;
    }

    /* Sidebar About Box */

    .baseer-about {
        background-color: #172B30;
        border: 1px solid #345257;
        border-radius: 17px;
        padding: 17px;
        margin-top: 10px;
        margin-bottom: 22px;
    }

    .baseer-about-title {
        color: #FFFFFF;
        font-size: 15px;
        font-weight: 650;
        margin-bottom: 11px;
        display: flex;
        align-items: center;
        gap: 9px;
    }

    .baseer-about-title svg {
        color: #76D9C3;
        flex-shrink: 0;
    }

    .baseer-about-text {
        color: #A8BABD;
        font-size: 13px;
        line-height: 1.7;
        font-weight: 400;
    }

    /* General text */

    h1, h2, h3 {
        color: #FFFFFF !important;
    }

    .stApp p,
    .stApp li {
        color: #E5EDF3;
    }

    /* Welcome mode section */

    .baseer-section-title {
        color: #FFFFFF;
        font-size: 21px;
        font-weight: 650;
        margin-top: 18px;
        margin-bottom: 5px;
    }

    .baseer-section-subtitle {
        color: #A8BABD;
        font-size: 14px;
        margin-bottom: 12px;
    }

    /* General buttons */

    .stButton button {
        background-color: #20363A !important;
        color: #FFFFFF !important;
        border: 1px solid #345257 !important;
        border-radius: 12px !important;
        transition: background-color 0.2s,
                    border-color 0.2s;
    }

    .stButton button:hover {
        background-color: #294B50 !important;
        color: #76D9C3 !important;
        border-color: #76D9C3 !important;
    }

    /* Compact interactive mode cards */

    div[class*="st-key-mode_"] button {
        height: 94px !important;
        min-height: 94px !important;
        width: 100% !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        align-items: flex-start !important;
        text-align: left !important;
        gap: 5px !important;
        padding: 12px 18px !important;
        border-radius: 15px !important;
        white-space: normal !important;
    }

    /* Align card title to the left */

    div[class*="st-key-mode_"] button
    [data-testid="stMarkdownContainer"] {
        width: 100% !important;
        align-self: stretch !important;
        text-align: left !important;
    }

    div[class*="st-key-mode_"] button
    [data-testid="stMarkdownContainer"] p {
        text-align: left !important;
        color: #FFFFFF !important;
        font-size: 15px !important;
        font-weight: 650 !important;
        line-height: 1.3 !important;
        margin: 0 !important;
    }

    /* Mode icons */

    div[class*="st-key-mode_"] button::before {
        color: #76D9C3;
        font-size: 20px;
        font-weight: 400;
        line-height: 1;
        display: block;
    }

    .st-key-mode_prep button::before {
        content: "▤";
    }

    .st-key-mode_mock button::before {
        content: "◎";
    }

    .st-key-mode_review button::before {
        content: "✓";
    }

    .st-key-mode_tips button::before {
        content: "✧";
    }

    /* Mode descriptions */

    div[class*="st-key-mode_"] button::after {
        display: block;
        color: #A8BABD;
        font-size: 12px;
        font-weight: 400;
        line-height: 1.35;
        text-align: left;
    }

    .st-key-mode_prep button::after {
        content: "Prepare with questions and tips";
    }

    .st-key-mode_mock button::after {
        content: "Practice a realistic interview";
    }

    .st-key-mode_review button::after {
        content: "Improve your interview answers";
    }

    .st-key-mode_tips button::after {
        content: "Build confidence and get ready";
    }

    /* Selected mode */

    .baseer-mode-label {
        color: #76D9C3;
        font-size: 13px;
        font-weight: 500;
        margin: 12px 0;
    }

    /* Chat messages */

    [data-testid="stChatMessage"] {
        background-color: #20363A !important;
        border: 1px solid #345257 !important;
        border-radius: 16px !important;
        padding: 15px !important;
        margin-bottom: 11px;
    }

    /* Chat input */

    [data-testid="stChatInput"] {
        background-color: #20363A !important;
        border: 1px solid #345257 !important;
        border-radius: 14px !important;
    }

    [data-testid="stChatInput"] textarea {
        color: #FFFFFF !important;
        background-color: transparent !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #A8BABD !important;
        opacity: 1;
    }

    /* Sidebar suggested questions */

    .baseer-prompt-heading {
        color: #FFFFFF;
        font-size: 17px;
        font-weight: 650;
        display: flex;
        align-items: center;
        gap: 9px;
        margin-bottom: 6px;
    }

    .baseer-prompt-heading svg {
        color: #76D9C3;
        flex-shrink: 0;
    }

    .baseer-prompt-description {
        color: #A8BABD;
        font-size: 12px;
        line-height: 1.6;
        margin-bottom: 13px;
    }

    .baseer-prompt-label {
        color: #76D9C3;
        font-size: 13px;
        font-weight: 650;
        margin-top: 15px;
        margin-bottom: 5px;
    }

    /* Plain prompt text instead of boxed code */

    [data-testid="stSidebar"] [data-testid="stCode"] {
        background: transparent !important;
        border: none !important;
        border-radius: 0 !important;
        box-shadow: none !important;
        padding: 0 !important;
        margin: 0 0 4px 0 !important;
    }

    [data-testid="stSidebar"] [data-testid="stCode"] pre {
        background: transparent !important;
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
        margin: 0 !important;
        overflow-x: hidden !important;
        white-space: pre-wrap !important;
        overflow-wrap: anywhere !important;
        word-break: normal !important;
    }

    [data-testid="stSidebar"] [data-testid="stCode"] code,
    [data-testid="stSidebar"] [data-testid="stCode"] span {
        color: #D6E4E6 !important;
        font-family: inherit !important;
        font-size: 12.5px !important;
        line-height: 1.65 !important;
        white-space: pre-wrap !important;
        overflow-wrap: anywhere !important;
    }

    /* Keep the copy control subtle */

    [data-testid="stSidebar"] [data-testid="stCode"] button {
        opacity: 0.6;
        border: none !important;
        background: transparent !important;
        box-shadow: none !important;
    }

    [data-testid="stSidebar"] [data-testid="stCode"] button:hover {
        opacity: 1;
        color: #76D9C3 !important;
    }

    /* Mobile */

    @media (max-width: 768px) {
        .baseer-name {
            font-size: 29px;
        }

        .baseer-description {
            font-size: 13px;
        }

        .baseer-section-title {
            font-size: 19px;
        }

        div[class*="st-key-mode_"] button {
            height: auto !important;
            min-height: 94px !important;
            padding: 12px !important;
        }

        div[class*="st-key-mode_"] button
        [data-testid="stMarkdownContainer"] p {
            font-size: 14px !important;
        }
    }

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. Baseer Header
# ==========================================

st.markdown("""
<div class="baseer-brand">
    <svg width="42" height="42"
         viewBox="0 0 24 24"
         fill="none" stroke="currentColor"
         stroke-width="1.8"
         stroke-linecap="round"
         stroke-linejoin="round">
        <circle cx="12" cy="12" r="10"/>
        <circle cx="12" cy="12" r="6"/>
        <circle cx="12" cy="12" r="2"/>
    </svg>
    <div class="baseer-name">Baseer | بصير</div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 4. Welcome Message
# ==========================================

welcome_lines = config["welcome"].split("\n", 1)

welcome_title = welcome_lines[0].strip()

welcome_description = (
    welcome_lines[1].strip()
    if len(welcome_lines) > 1 else ""
)

st.markdown(f"""
<div class="baseer-welcome">
    {html.escape(welcome_title)}
</div>
<div class="baseer-description">
    {html.escape(welcome_description)}
</div>
""", unsafe_allow_html=True)

# ==========================================
# 5. Connect to AI Model
# ==========================================

if config["use_local"]:
    from langchain_ollama import ChatOllama

    llm = ChatOllama(model=config["model"])

else:
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(
        base_url=os.environ["BASE_URL"],
        api_key=os.environ["API_KEY"],
        model=config["model"]
    )

# ==========================================
# 6. Assistant Modes
# ==========================================

MODES = {
    "prep": {
        "name": "Interview Prep",
        "start": (
            "Welcome to Interview Prep! Tell me your target job "
            "or ask for interview questions, sample answers, or tips."
        ),
        "instruction": (
            "Focus on interview preparation. Provide relevant questions, "
            "sample answers, and practical guidance. Do not start "
            "a mock interview unless the user requests it."
        )
    },

    "mock": {
        "name": "Mock Interview",
        "start": (
            "Let's practice! What job position are you preparing for? "
            "I'll ask one interview question at a time."
        ),
        "instruction": (
            "The user selected Mock Interview mode. Act as a realistic "
            "interviewer. Ask one question at a time, wait for the answer, "
            "give brief feedback, then proceed to the next question. "
            "Remember previous questions and avoid repeating them."
        )
    },

    "review": {
        "name": "Answer Review",
        "start": (
            "Let's improve your answer! Share an interview question "
            "and your answer, and I'll give you constructive feedback."
        ),
        "instruction": (
            "Focus on reviewing interview answers. Identify strengths, "
            "areas for improvement, and actionable suggestions. "
            "Suggest a better answer when useful. Never invent "
            "personal experience."
        )
    },

    "tips": {
        "name": "Interview Tips",
        "start": (
            "Ready to feel more confident? Ask me about interview "
            "preparation, communication, or handling difficult questions."
        ),
        "instruction": (
            "Focus on practical interview tips and professional "
            "communication. Keep advice concise, clear, and actionable."
        )
    }
}

# ==========================================
# 7. Suggested Questions
# ==========================================

SAMPLE_QUESTIONS = {
    "prep": (
        "Give me 5 common Data Analyst interview "
        "questions with brief tips."
    ),

    "mock": (
        "Start a mock interview for a Data Analyst "
        "internship. Ask one question at a time."
    ),

    "review": (
        "Review my answer to 'Tell me about yourself': "
        "I'm a recent graduate who enjoys working with data."
    ),

    "tips": (
        "What are the 5 most important tips for "
        "a successful job interview?"
    )
}

# ==========================================
# 8. Session State
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "mode" not in st.session_state:
    st.session_state.mode = None

# ==========================================
# 9. Sidebar
# ==========================================

with st.sidebar:

    disclaimer = html.escape(config["disclaimer"])

    st.markdown(f"""
    <div class="baseer-about">
        <div class="baseer-about-title">
            <svg width="20" height="20"
                 viewBox="0 0 24 24"
                 fill="none"
                 stroke="currentColor"
                 stroke-width="2"
                 stroke-linecap="round"
                 stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"/>
                <path d="M12 16v-4"/>
                <path d="M12 8h.01"/>
            </svg>
            About this assistant
        </div>
        <div class="baseer-about-text">
            {disclaimer}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Plain suggested questions with copy support

    st.markdown("""
    <div class="baseer-prompt-heading">
        <svg width="20" height="20"
             viewBox="0 0 24 24"
             fill="none"
             stroke="currentColor"
             stroke-width="2"
             stroke-linecap="round"
             stroke-linejoin="round">
            <path d="M9 18h6"/>
            <path d="M10 22h4"/>
            <path d="M9 14c-1.3-1-2-2.3-2-4a5 5 0 0 1 10 0c0 1.7-.7 3-2 4l-1 2h-4z"/>
        </svg>
        Try a question
    </div>
    <div class="baseer-prompt-description">
        Copy a suggested question and paste it into the chat.
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.mode is None:
        visible_modes = list(SAMPLE_QUESTIONS.keys())
    else:
        visible_modes = [st.session_state.mode]

    for mode_id in visible_modes:
        st.markdown(
            f'<div class="baseer-prompt-label">'
            f'{html.escape(MODES[mode_id]["name"])}'
            f'</div>',
            unsafe_allow_html=True
        )

        # Styled to look like normal text, not a code box
        st.code(
            SAMPLE_QUESTIONS[mode_id],
            language=None
        )

# ==========================================
# 10. Mode Selection
# ==========================================

def select_mode(mode):
    st.session_state.mode = mode
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": MODES[mode]["start"]
        }
    ]

# ==========================================
# 11. Welcome Mode Cards
# ==========================================

if (
    st.session_state.mode is None
    and not st.session_state.messages
):

    st.markdown("""
    <div class="baseer-section-title">
        How can Baseer help you today?
    </div>
    <div class="baseer-section-subtitle">
        Choose how you'd like to prepare.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        if st.button(
            "Interview Prep",
            key="mode_prep",
            use_container_width=True
        ):
            select_mode("prep")
            st.rerun()

        if st.button(
            "Answer Review",
            key="mode_review",
            use_container_width=True
        ):
            select_mode("review")
            st.rerun()

    with col2:
        if st.button(
            "Mock Interview",
            key="mode_mock",
            use_container_width=True
        ):
            select_mode("mock")
            st.rerun()

        if st.button(
            "Interview Tips",
            key="mode_tips",
            use_container_width=True
        ):
            select_mode("tips")
            st.rerun()

# ==========================================
# 12. Selected Mode
# ==========================================

if st.session_state.mode is not None:

    mode_name = MODES[st.session_state.mode]["name"]

    st.markdown(
        f'<div class="baseer-mode-label">'
        f'● {html.escape(mode_name)}</div>',
        unsafe_allow_html=True
    )

    if st.button("← Choose another mode"):
        st.session_state.mode = None
        st.session_state.messages = []
        st.rerun()

# ==========================================
# 13. Display Conversation
# ==========================================

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# ==========================================
# 14. Ask Gemini with Conversation Memory
# ==========================================

def ask():
    system_text = config["system_prompt"].strip()

    if st.session_state.mode is not None:
        system_text += (
            "\n\nCurrent mode instructions:\n"
            + MODES[st.session_state.mode]["instruction"]
        )

    messages = [("system", system_text)]

    for message in st.session_state.messages:
        role = (
            "human"
            if message["role"] == "user"
            else "assistant"
        )
        messages.append((role, message["content"]))

    return llm.invoke(messages).content

# ==========================================
# 15. Chat Input
# ==========================================

question = st.chat_input("Ask Baseer anything...")

if question:
    if st.session_state.mode is None:
        st.session_state.mode = "prep"

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    try:
        with st.spinner("Baseer is thinking..."):
            answer = ask()
    except Exception:
        answer = config["friendly_error"]

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()
