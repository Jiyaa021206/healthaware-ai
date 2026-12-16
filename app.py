import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo
from chatbot import HealthAssistant
from content import HEALTH_TOPICS, NUTRITION_FOODS, MYTHS, DAILY_TIPS, QUIZ_SETS

st.set_page_config(page_title="HealthAware AI | Version 2.0", page_icon="🌿", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'DM Sans',sans-serif;}
.stApp {background:linear-gradient(180deg,#f4faf6 0%,#f8faf9 55%,#f1f7f3 100%);}
.block-container {padding-top:1.6rem;padding-bottom:3rem;max-width:1250px;}
.hero {background:linear-gradient(120deg,#103c32 0%,#1c6954 60%,#58a77b 100%);padding:2.2rem 2.4rem;border-radius:24px;color:white;margin-bottom:1.35rem;box-shadow:0 12px 30px rgba(20,80,60,.13);}
.hero h1 {font-family:'Manrope',sans-serif;font-size:2.55rem;margin:0 0 .5rem;color:white;}
.hero p {font-size:1.02rem;color:#e4f3e9;max-width:760px;margin:0;}
.eyebrow {text-transform:uppercase;letter-spacing:2px;font-size:.72rem;font-weight:700;color:#c3e9d0;margin-bottom:.7rem;}
.panel {background:white;border:1px solid #e1ece5;border-radius:17px;padding:1.1rem 1.2rem;height:100%;box-shadow:0 5px 16px rgba(24,70,49,.035);}
.panel h3 {font-family:'Manrope',sans-serif;color:#1b4b3a;margin:.2rem 0 .4rem;}
.panel p {color:#111111;font-size:.92rem;}
.kicker {color:#39816a;font-weight:700;text-transform:uppercase;letter-spacing:1.4px;font-size:.72rem;}
.big-emoji {font-size:2rem;line-height:1.5;}
.tip-card {background:linear-gradient(120deg,#e4f5e9,#f6fbf6);border:1px solid #cfe8d7;border-radius:20px;padding:1.4rem 1.6rem;}
.doctor {background:linear-gradient(120deg,#e9f6ef,#f8fcf9);border:1px solid #d5eadc;border-radius:18px;padding:1rem 1.2rem;}
/* Improve readability: make Streamlit's muted/default text dark black. */
.stApp, .stApp p, .stApp li, .stApp label, .stApp small,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricValue"],
.stApp [data-testid="stMetricDelta"],
.stApp [data-testid="stExpander"] summary,
.stApp [data-testid="stChatMessage"] p,
.stApp .stTextInput input, .stApp .stTextArea textarea,
.stApp .stSelectbox, .stApp .stRadio,
.stApp [data-baseweb="select"] * {
    color: #111111 !important;
}
.stApp .panel p, .stApp .doctor span {color:#111111 !important;}
/* Keep the hero's intentional white/light text contrast. */
.stApp .hero, .stApp .hero h1 {color:#ffffff !important;}
.stApp .hero p {color:#e4f3e9 !important;}
.stApp .eyebrow {color:#c3e9d0 !important;}
/* Keep green accent headings as designed. */
.stApp .panel h3 {color:#1b4b3a !important;}
.stApp .kicker {color:#245c49 !important;}
div[data-testid="stChatMessage"] {background:white;border:1px solid #e5eee8;border-radius:15px;padding:.75rem;}
.stButton>button {border-radius:10px;font-weight:650;border:1px solid #cbdcd1;}
.stButton>button[kind="primary"] {background:#1d6651;border-color:#1d6651;}
div[data-testid="stTabs"] button {font-weight:650;}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

assistant = HealthAssistant()
pages = ["Overview","Ask HealthAware","Health Library","Nutrition Guide","Myth vs Fact","Knowledge Quiz","Daily Health Tips"]

with st.sidebar:
    st.markdown("## 🌿 HealthAware AI")
    st.caption("Version 2.0 · Health awareness & education")
    page = st.radio("EXPLORE", pages, label_visibility="collapsed")
    st.divider()
    st.markdown("**Our purpose**")
    st.caption("SDG 3 — Good Health and Well-being")
    st.caption("Educational prototype. Not a medical service.")
    st.markdown("---")
    st.caption("Built with Python · Streamlit · scikit-learn")

st.markdown("""
<div class="hero">
<div class="eyebrow">SDG 3 · GOOD HEALTH AND WELL-BEING · VERSION 2.0</div>
<h1>Small steps. Healthier everyday choices.</h1>
<p>Explore practical health knowledge, understand everyday prevention, discover food information and learn through interactive activities.</p>
</div>
""", unsafe_allow_html=True)

if page == "Overview":
    st.markdown('<div class="kicker">WELCOME TO HEALTHAWARE</div>', unsafe_allow_html=True)
    st.title("Your everyday health-awareness hub 🌱")
    st.write("Explore seven learning areas designed to make general health information approachable and useful.")
    c1,c2,c3,c4 = st.columns(4)
    for col, emoji, number, label in [
        (c1,"📚",str(len(HEALTH_TOPICS)),"Library topics"),
        (c2,"🥗",str(len(NUTRITION_FOODS)),"Food entries"),
        (c3,"🧠",str(len(MYTHS)),"Myths checked"),
        (c4,"🏆",str(sum(len(qs) for _,qs in QUIZ_SETS)),"Quiz questions")
    ]:
        with col: st.metric(f"{emoji} {label}",number)
    st.markdown("### Explore your wellness toolkit")
    cards = [
        ("🏃","Move more","Discover ways everyday activity can support wellbeing."),
        ("🥦","Eat with variety","Explore food groups and approximate nutrition values."),
        ("🧼","Build healthy habits","Learn about hygiene, food safety and oral care."),
        ("🩺","Ask the learning assistant","Get FAQ-based educational answers from the curated library."),
        ("👨‍👩‍👧","Share awareness","Use simple learning points to start informed conversations."),
        ("🌳","Care for your surroundings","Notice how clean, safe environments support wellbeing.")
    ]
    cols=st.columns(3)
    for i,(emoji,title,desc) in enumerate(cards):
        with cols[i%3]:
            st.markdown(f'<div class="panel"><div class="big-emoji">{emoji}</div><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
    st.write("")
    st.markdown("### A few everyday reminders")
    x,y,z=st.columns(3)
    with x: st.info("💧 Keep safe drinking water accessible.")
    with y: st.info("🌙 Make space for regular, restorative sleep.")
    with z: st.info("🤝 Health information is strongest when shared responsibly.")
    st.markdown("### Our commitment")
    st.write("HealthAware AI supports SDG 3 through accessible health education. It does not diagnose symptoms, assess medical risk, recommend personal treatment or prescribe medicines.")
    st.caption("Illustrations in this student prototype use emoji and CSS cards; internet access is not required for the main learning content.")

elif page == "Ask HealthAware":
    st.markdown('<div class="kicker">YOUR HEALTH EDUCATION COMPANION</div>',unsafe_allow_html=True)
    st.title("Ask HealthAware 🩺")
    st.markdown('<div class="doctor"><span style="font-size:2.4rem">👩‍⚕️</span> <b>Dr. HealthAware — Learning Assistant</b><br><span style="color:#60756a">I can explain general topics from my curated health-awareness library. I cannot diagnose, prescribe or assess emergencies.</span></div>',unsafe_allow_html=True)
    st.write("Ask about hand hygiene, sleep, physical activity, vaccination awareness, food safety, hydration, oral health or nutrition.")
    if "chat_history_v2" not in st.session_state: st.session_state.chat_history_v2=[]
    for role,msg in st.session_state.chat_history_v2:
        with st.chat_message(role,avatar="👤" if role=="user" else "👩‍⚕️"):
            st.markdown(msg)
    prompt=st.chat_input("Ask a general health-awareness question...")
    if prompt:
        st.session_state.chat_history_v2.append(("user",prompt))
        answer,confidence,topic=assistant.answer(prompt)
        st.session_state.chat_history_v2.append(("assistant",answer))
        st.rerun()
    if st.session_state.chat_history_v2 and st.button("🗑️ Clear conversation"):
        st.session_state.chat_history_v2=[]
        st.rerun()
    with st.expander("Suggested questions"):
        for q in ["Why is handwashing important?","How can I improve my sleep routine?","Why is physical activity important?","How can I prevent food poisoning?","Why is oral hygiene important?"]:
            st.markdown(f"- {q}")
    st.caption("Method: TF-IDF vectorisation + cosine similarity over a fixed FAQ knowledge base. This is retrieval-based NLP, not a generative AI model.")

elif page == "Health Library":
    st.markdown('<div class="kicker">LEARN AT YOUR OWN PACE</div>',unsafe_allow_html=True)
    st.title("Health awareness library 📚")
    selected=st.selectbox("Choose a topic",list(HEALTH_TOPICS.keys()),format_func=lambda x:f"{HEALTH_TOPICS[x]['emoji']}  {x}")
    item=HEALTH_TOPICS[selected]
    st.markdown(f'<div class="panel"><div class="big-emoji">{item["emoji"]}</div><h3>{item["heading"]}</h3><p>{item["intro"]}</p></div>',unsafe_allow_html=True)
    st.markdown("### Why does it matter?")
    st.write(item["why"])
    st.markdown("### Healthy practices")
    for point in item["points"]: st.markdown(f"- {point}")
    st.success(f"💡 Remember: {item['remember']}")

elif page == "Nutrition Guide":
    st.markdown('<div class="kicker">FOOD KNOWLEDGE · APPROXIMATE VALUES</div>',unsafe_allow_html=True)
    st.title("Nutrition guide 🥗")
    st.write("Explore 52 common food entries grouped by meal. Nutrition values are estimates and vary with ingredients, brands, portions and cooking methods.")
    meal=st.selectbox("Filter by meal",["All meals","Breakfast","Lunch","Snacks","Dinner"])
    search=st.text_input("Search foods",placeholder="e.g. idli, dal, banana...")
    foods=[f for f in NUTRITION_FOODS if (meal=="All meals" or f["meal"]==meal) and search.lower() in f["name"].lower()]
    st.caption(f"Showing {len(foods)} of {len(NUTRITION_FOODS)} foods")
    for start in range(0,len(foods),2):
        cols=st.columns(2)
        for col,food in zip(cols,foods[start:start+2]):
            with col:
                st.markdown(f'<div class="panel"><div class="big-emoji">{food["emoji"]}</div><h3>{food["name"]}</h3><p><b>{food["meal"]}</b> · Serving: {food["serving"]}</p><h3>{food["calories"]} kcal</h3><p>Protein: {food["protein"]} g · Carbs: {food["carbs"]} g · Fat: {food["fat"]} g<br>Vitamins: {food["vitamins"]}</p></div>',unsafe_allow_html=True)
    st.warning("Values are approximate educational estimates per stated serving, not laboratory analysis or personalised dietary targets. For medical nutrition needs, consult a registered dietitian or qualified healthcare professional.")

elif page == "Myth vs Fact":
    st.markdown('<div class="kicker">PAUSE · CHECK · LEARN</div>',unsafe_allow_html=True)
    st.title("Myth vs Fact 🔍")
    st.write("Explore 20 common health claims and the context behind each fact.")
    search=st.text_input("Find a myth or topic",placeholder="Search myths...")
    filtered=[m for m in MYTHS if search.lower() in " ".join(m[:3]).lower()]
    st.caption(f"{len(filtered)} entries")
    for i,(myth,fact,explanation,emoji) in enumerate(filtered,1):
        with st.expander(f"{emoji}  MYTH {i:02}: {myth}"):
            st.markdown(f"**✅ FACT: {fact}**")
            st.write(explanation)

elif page == "Knowledge Quiz":
    st.markdown('<div class="kicker">LEARN BY PLAYING</div>',unsafe_allow_html=True)
    st.title("Knowledge quiz 🏆")
    st.write("Eight sets, ten questions each. Select a set and answer all ten questions.")
    set_names=[name for name,_ in QUIZ_SETS]
    selected_set=st.selectbox("Choose quiz set",set_names)
    set_index=set_names.index(selected_set)
    questions=QUIZ_SETS[set_index][1]
    state_key=f"quiz_result_{set_index}"
    with st.form(f"quiz_form_{set_index}"):
        answers=[]
        for i,q in enumerate(questions):
            st.markdown(f"**{i+1}. {q[0]}**")
            answers.append(st.radio("Choose one",q[1],key=f"quiz_{set_index}_{i}",index=None,label_visibility="collapsed"))
        submitted=st.form_submit_button("Check my answers",type="primary")
    if submitted:
        score=sum(1 for i,q in enumerate(questions) if answers[i] is not None and answers[i]==q[1][q[2]])
        st.session_state[state_key]={"score":score,"answers":answers}
    if state_key in st.session_state:
        result=st.session_state[state_key]
        st.subheader(f"Your score: {result['score']} / 10")
        st.progress(result["score"]/10)
        for i,q in enumerate(questions):
            correct=q[1][q[2]]
            if result["answers"][i]==correct:
                st.success(f"🔥 Q{i+1}: Correct! +1 point. {q[3]}")
            else:
                st.error(f"😔 Q{i+1}: Try again. Correct answer: {correct}. {q[3]}")
        if st.button("Retake this set"):
            del st.session_state[state_key]
            st.rerun()
    st.caption("Each correct answer earns one point. Results reflect only the knowledge covered in this quiz, not health status.")

elif page == "Daily Health Tips":
    st.markdown('<div class="kicker">SMALL ACTIONS · REPEATED</div>',unsafe_allow_html=True)
    st.title("Daily health tips 🌞")
    now=datetime.now(ZoneInfo("Asia/Kolkata"))
    tip_index=now.timetuple().tm_yday % len(DAILY_TIPS)
    title,body,emoji=DAILY_TIPS[tip_index]
    st.markdown(f'<div class="tip-card"><div class="kicker">TIP OF THE DAY · {now.strftime("%d %B %Y")}</div><div style="font-size:2.4rem;margin-top:.5rem">{emoji}</div><h2 style="color:#174b38">{title}</h2><p style="font-size:1.05rem;color:#526b5d">{body}</p></div>',unsafe_allow_html=True)
    st.write("")
    a,b=st.columns(2)
    with a: st.metric("India Standard Time",now.strftime("%I:%M:%S %p"))
    with b: st.metric("Date",now.strftime("%A, %d %B %Y"))
    st.caption("The clock updates when the page reruns or is refreshed. The daily tip rotates using the date in Asia/Kolkata.")
    with st.expander("Browse all 20 health tips"):
        for i,(t,b,e) in enumerate(DAILY_TIPS,1):
            st.markdown(f"**{i:02}. {e} {t}** — {b}")

st.divider()
st.caption("HealthAware AI · Version 2.0 · Student project supporting SDG 3: Good Health and Well-being.")
st.caption("Educational use only. Not a diagnosis, prescription, emergency service or substitute for qualified healthcare advice.")
