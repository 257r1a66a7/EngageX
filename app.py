# ENGAGEX: social media engagement agent with Hindsight memory
# Run: python -m streamlit run app.py --theme.base light --theme.primaryColor "#d9a7ae"
import os

import pandas as pd
import streamlit as st
from groq import Groq
from hindsight_client import Hindsight

st.set_page_config(page_title="ENGAGEX", layout="wide", initial_sidebar_state="expanded")
memory = Hindsight(base_url=os.environ["HINDSIGHT_URL"], api_key=os.getenv("HINDSIGHT_API_KEY"))
llm = Groq()
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# --u is one pixel of the design picture, scaled to fit the browser window
st.markdown("""<style>
:root { --u:min(.112vw, .172vh); }
.stApp { background:#fffbf9; }
.stApp, .stApp p, .stApp input, .stApp textarea, .stApp button, .stApp h3, .stApp [data-baseweb="select"] {
  font-family:"Segoe UI", system-ui, sans-serif; color:#5c4f55; }
.stApp p, .stApp input, .stApp [data-baseweb="select"] { font-size:calc(var(--u)*13); }
[data-testid="stHeader"], [data-testid="stSidebarHeader"], [data-testid="InputInstructions"],
[data-testid="stSidebarCollapseButton"] { display:none; }
[data-testid="stElementContainer"]:has(style) { display:none; }
[data-testid="stMainBlockContainer"] { max-width:100%;
  padding:calc(var(--u)*24) calc(var(--u)*24) calc(var(--u)*24) calc(var(--u)*17); }

/* sidebar */
[data-testid="stSidebar"] { background:#f9ecee; border-radius:calc(var(--u)*18);
  margin:calc(var(--u)*24) 0 0 calc(var(--u)*24); height:calc(var(--u)*518) !important;
  width:calc(var(--u)*209) !important; min-width:calc(var(--u)*209) !important; }
[data-testid="stSidebarUserContent"] { padding:calc(var(--u)*20) calc(var(--u)*18); }
.logo { font-size:calc(var(--u)*23); font-weight:600; color:#5c4f55; margin-bottom:calc(var(--u)*6); }
[data-testid="stSidebar"] [role="radiogroup"] { gap:calc(var(--u)*12); width:100%; }
[data-testid="stSidebar"] [role="radiogroup"] label { width:100%; height:calc(var(--u)*37); margin:0;
  padding:0 calc(var(--u)*9); border-radius:calc(var(--u)*10); align-items:center; }
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child { display:none; }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) { background:#fff; }
[data-testid="stSidebar"] [data-testid="stExpander"] { margin-top:calc(var(--u)*90); }
[data-testid="stSidebar"] [data-testid="stExpander"] details { border:none; }

/* banner */
.banner { display:flex; justify-content:space-between; align-items:center; box-sizing:border-box;
  height:calc(var(--u)*103); background:#fcf3f2; border-radius:calc(var(--u)*16);
  padding:0 calc(var(--u)*18) 0 calc(var(--u)*16); font-size:calc(var(--u)*19); color:#5c4f55; }
.banner svg { width:calc(var(--u)*90); height:calc(var(--u)*70); }

/* cards */
.st-key-formcard, .st-key-draftcard { background:#fff; border:none !important;
  border-radius:calc(var(--u)*16); padding:calc(var(--u)*16); height:calc(var(--u)*400);
  overflow-y:auto; flex-wrap:nowrap; gap:calc(var(--u)*13); }

/* inputs */
[data-baseweb="input"], [data-baseweb="select"] > div { background:#fff !important;
  border:1px solid #e6e1e3 !important; border-radius:calc(var(--u)*10) !important;
  height:calc(var(--u)*40); min-height:calc(var(--u)*40); }
[data-baseweb="base-input"] { background:#fff !important; }

/* format pills and buttons */
[data-testid^="stBaseButton-pills"] { background:#fcf5f6; border:none; border-radius:calc(var(--u)*18);
  height:calc(var(--u)*32); padding:0 calc(var(--u)*14); margin-right:calc(var(--u)*4); }
[data-testid="stBaseButton-pillsActive"] { background:#f5dde1; }
.stButton button { background:#f5dde1; border:none; border-radius:calc(var(--u)*22);
  min-height:calc(var(--u)*37); padding:0 calc(var(--u)*18); }
.stButton button:hover { background:#efced4; color:#5c4f55; }
/* exact sizes, measured from the 892 x 567 picture */
:root { --u:min(.112vw, .176vh); }
[data-testid="stSidebar"] { margin:calc(var(--u)*20) 0 0 calc(var(--u)*18); height:calc(var(--u)*520) !important;
  width:calc(var(--u)*210) !important; min-width:calc(var(--u)*210) !important; max-width:calc(var(--u)*210) !important;
  border:none; transform:none !important; }
[data-testid="stSidebarUserContent"] { padding:calc(var(--u)*20) calc(var(--u)*19); }
[data-testid="stSidebarUserContent"] [data-testid="stVerticalBlock"] { gap:0; }
.logo { height:calc(var(--u)*34); line-height:calc(var(--u)*34); margin:0 0 calc(var(--u)*10); }
[data-testid="stSidebar"] [role="radiogroup"] { gap:calc(var(--u)*13); }
[data-testid="stSidebar"] [role="radiogroup"] label { height:calc(var(--u)*36); }
[data-testid="stMainBlockContainer"] { padding:calc(var(--u)*20) calc(var(--u)*30) 0 calc(var(--u)*16); }
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] { gap:calc(var(--u)*12); }
.banner { height:calc(var(--u)*104); }
[data-testid="stHorizontalBlock"]:has(.st-key-formcard) { gap:calc(var(--u)*12); }
.st-key-formcard, .st-key-draftcard { height:calc(var(--u)*404); padding:calc(var(--u)*17) calc(var(--u)*16); gap:calc(var(--u)*12); }
.st-key-draftcard { padding-top:calc(var(--u)*18); padding-left:calc(var(--u)*17); }
.st-key-formcard [role="radiogroup"], .st-key-formcard [data-testid="stButtonGroup"] > div { gap:calc(var(--u)*8); }
[data-testid^="stBaseButton-pills"] { height:calc(var(--u)*33); min-height:calc(var(--u)*33); margin:0; }
.st-key-formcard .stButton button { width:calc(var(--u)*129); min-height:calc(var(--u)*38); }
/* force the light look, even if Streamlit or Windows is in dark mode */
:root, .stApp { color-scheme:light; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background:#fffbf9 !important; }

/* text box and dropdowns: white with a thin soft border */
.stTextInput > div:last-child, .stSelectbox > div:last-child, .stNumberInput > div:last-child, .stTextArea > div:last-child {
  background:#fff !important; border:1px solid #e6e1e3 !important; border-radius:calc(var(--u)*10) !important; overflow:hidden; }
.stTextInput > div:last-child, .stSelectbox > div:last-child { height:calc(var(--u)*40) !important; min-height:calc(var(--u)*40) !important;
  display:flex; align-items:center; }
.stTextInput > div:last-child > *, .stSelectbox > div:last-child > * { width:100%; }
.stTextInput > div:last-child *, .stSelectbox > div:last-child *, .stNumberInput > div:last-child *, .stTextArea > div:last-child * {
  background:transparent !important; border:none !important; box-shadow:none !important;
  color:#5c4f55 !important; -webkit-text-fill-color:#5c4f55; }
.stApp input::placeholder, .stApp textarea::placeholder { color:#6f636a !important; -webkit-text-fill-color:#6f636a; opacity:1; }
.stSelectbox svg { display:none; }
[data-baseweb="popover"] *, [role="listbox"], [role="option"] { background-color:#fff !important; color:#5c4f55 !important; }

/* Reel / Post / Video / Short */
[data-testid="stButtonGroup"] button { background:#fcf5f6 !important; border:none !important; color:#5c4f55 !important; }
[data-testid="stButtonGroup"] button[data-testid$="Active"], [data-testid="stButtonGroup"] button[kind$="Active"],
[data-testid="stButtonGroup"] button[aria-checked="true"], [data-testid="stButtonGroup"] button[aria-pressed="true"] { background:#f5dde1 !important; }
[data-testid="stButtonGroup"] button * { color:#5c4f55 !important; }
.stButton button { background:#f5dde1 !important; border:none !important; color:#5c4f55 !important; }

/* sidebar: no radio dots, no divider line */
[data-testid="stSidebar"] { background:#f9ecee !important; border:none !important; box-shadow:none !important; }
[data-testid="stSidebar"] > div:not([data-testid="stSidebarContent"]) { display:none !important; }
[data-testid="stSidebar"] .stRadio label div:not(:has([data-testid="stMarkdownContainer"])):not([data-testid="stMarkdownContainer"]):not([data-testid="stMarkdownContainer"] *) { display:none !important; }
[data-testid="stSidebar"] .stRadio label { display:flex; padding:0 calc(var(--u)*9) !important; margin:0 !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] { margin:0 !important; }
[data-testid="stSidebar"] .stRadio { margin-top:calc(var(--u)*10); }
.stApp .logo { font-family:"Segoe UI", system-ui, sans-serif !important; margin:0; }

/* cards: full height, with space under the banner */
.st-key-formcard, .st-key-draftcard { background:#fff !important; height:auto !important;
  min-height:calc(var(--u)*404) !important; box-sizing:border-box; justify-content:flex-start; }
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] { gap:0 !important; }
[data-testid="stHorizontalBlock"]:has(.st-key-formcard) { margin-top:calc(var(--u)*12); }
/* typed text and cursor stay dark, also while the box is selected */
html body .stApp input, html body .stApp input:focus, html body .stApp textarea, html body .stApp textarea:focus {
  color:#5c4f55 !important; -webkit-text-fill-color:#5c4f55 !important; caret-color:#5c4f55 !important;
  background-color:#fff !important; }
/* typing area fills the whole box so text and cursor are always visible */
.stApp .stTextInput > div:last-child { position:relative !important; }
.stApp .stTextInput > div:last-child * { position:static !important; }
.stApp .stTextInput > div:last-child *::before, .stApp .stTextInput > div:last-child *::after { display:none !important; }
html body .stApp .stTextInput > div:last-child input {
  position:absolute !important; inset:0 !important; z-index:5; width:100% !important; height:100% !important;
  box-sizing:border-box !important; margin:0 !important; padding:0 calc(var(--u)*11) !important;
  font-size:calc(var(--u)*13) !important; line-height:normal !important; text-indent:0 !important; opacity:1 !important; }
[data-testid="stSidebar"] .stRadio [data-testid="stWidgetLabel"] { display:none !important; }
</style>""", unsafe_allow_html=True)

ss = st.session_state
ss.setdefault("posts", [
    {"Topic": "Behind the scenes", "Type": "Instagram Reel", "Likes": 840, "Comments": 96},
    {"Topic": "Customer story", "Type": "YouTube Short", "Likes": 690, "Comments": 75},
    {"Topic": "Weekend discount", "Type": "Instagram Image", "Likes": 110, "Comments": 4},
])


def describe(p, note=""):
    return f"{p['Type']}, topic: {p['Topic']}. Likes {p['Likes']}, comments {p['Comments']}. {note}"


def ask(prompt):
    res = llm.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}])
    return res.choices[0].message.content


with st.sidebar:
    st.markdown('<div class="logo">ENGAGEX</div>', unsafe_allow_html=True)
    page = st.radio("Menu", ["Create", "My posts", "Insights", "Ask"], label_visibility="collapsed")

ss.setdefault("bank", "demo-bakery")
ss.setdefault("about", "")
ss.setdefault("use_memory", True)
bank, about, use_memory = ss.bank, ss.about, ss.use_memory


def recall(query):
    if not use_memory:
        return "No history."
    return "\n".join(r.text for r in memory.recall(bank_id=bank, query=query).results) or "No history."


if page == "Create":
    st.markdown('<div class="banner"><span>What shall we post today?</span>'
                '<svg viewBox="0 0 90 70"><rect x="27" y="4" width="36" height="62" rx="8" fill="#e9c3ca"/>'
                '<rect x="31" y="12" width="28" height="44" rx="4" fill="#fff"/><circle cx="45" cy="34" r="9" fill="#d3dff0"/>'
                '<circle cx="12" cy="20" r="8" fill="#d3dff0"/><circle cx="76" cy="50" r="10" fill="#e9c3ca"/></svg></div>',
                unsafe_allow_html=True)
    left, right = st.columns(2, gap="small")
    with left, st.container(key="formcard"):
        topic = st.text_input("Topic", placeholder="Topic", label_visibility="collapsed")
        platform = st.selectbox("Platform", ["Instagram", "YouTube"], format_func=lambda x: f"Platform: {x}", label_visibility="collapsed")
        fmt = st.pills("Format", ["Reel", "Post", "Video", "Short"], default="Reel", label_visibility="collapsed") or "Reel"
        tone = st.selectbox("Tone", ["Friendly", "Calm", "Playful"], format_func=lambda x: f"Tone: {x}", label_visibility="collapsed")
        go = st.button("Suggest a post")
    with right, st.container(key="draftcard"):
        if go and not topic:
            st.write("Type a topic first.")
        if go and topic:
            with st.spinner("Writing..."):
                history = recall(f"What worked or failed for posts about {topic}?")
                ss.draft = ask(f"Brand: {about or 'not given'}\nPast results:\n{history}\n\nWrite a {tone} {platform} {fmt} "
                               f"about {topic}: hook, caption, hashtags, best time and one line on why. Sound natural and brief. "
                               "If there is no history, say the advice is general.")
        st.write(ss.get("draft", "Your draft appears here"))

elif page == "My posts":
    with st.expander("Brand settings"):
        ss.bank = bank = st.text_input("Account name", ss.bank)
        ss.about = st.text_area("What do you do, and for whom?", ss.about)
        ss.use_memory = st.toggle("Use memory", ss.use_memory)
        if st.button("Teach sample posts"):
            with st.spinner("Learning..."):
                for p in ss.posts:
                    memory.retain(bank_id=bank, content=describe(p))
            st.success("Done")
    st.dataframe(pd.DataFrame(ss.posts), hide_index=True)
    st.subheader("Add a result")
    with st.container(border=True):
        a, b = st.columns(2)
        new = {"Topic": a.text_input("Post topic"),
               "Type": b.selectbox("Type", ["Instagram Reel", "Instagram Image", "YouTube Video", "YouTube Short"]),
               "Likes": a.number_input("Likes", 0), "Comments": b.number_input("Comments", 0)}
        note = st.text_input("What did people say?")
        if st.button("Save") and new["Topic"]:
            memory.retain(bank_id=bank, content=describe(new, note))
            ss.posts.append(new)
            st.rerun()

elif page == "Insights":
    df = pd.DataFrame(ss.posts)
    a, b, c = st.columns(3)
    a.metric("Posts", len(df))
    b.metric("Total likes", int(df.Likes.sum()))
    c.metric("Best post", df.loc[df.Likes.idxmax(), "Topic"])
    st.bar_chart(df, x="Topic", y="Likes", color="#e9c3ca")
    if st.button("What does my audience enjoy?"):
        with st.spinner("Thinking..."):
            st.write(memory.reflect(bank_id=bank, query="What works, what fails and what should we try next?").text)

else:
    q = st.text_input("Ask anything about your content", placeholder="What should I post this weekend?")
    if st.button("Ask") and q:
        with st.spinner("Thinking..."):
            st.info(ask(f"You are a friendly social media coach. Brand: {about}\nMemories:\n{recall(q)}\nQuestion: {q}\nAnswer briefly."))