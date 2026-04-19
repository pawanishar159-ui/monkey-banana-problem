import streamlit as st
import time

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="🐒 Monkey & Banana",
    page_icon="🍌",
    layout="wide",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka+One&family=Nunito:wght@400;600;800&display=swap');

/* ---------- base ---------- */
html, body, [data-testid="stAppViewContainer"] {
    background: #1a0a2e !important;
    font-family: 'Nunito', sans-serif;
}
[data-testid="stAppViewContainer"] > .main { background: transparent !important; }
[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { background: #120720 !important; }

/* ---------- title ---------- */
.title-block {
    text-align: center;
    padding: 18px 0 6px;
}
.title-block h1 {
    font-family: 'Fredoka One', cursive;
    font-size: 3rem;
    background: linear-gradient(90deg, #FFD700, #FF6B35, #FF1493);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    letter-spacing: 2px;
}
.title-block p {
    color: #b899d4;
    font-size: 1rem;
    margin: 4px 0 0;
}

/* ---------- room / scene ---------- */
.scene-wrapper {
    background: linear-gradient(180deg, #0d1b3e 0%, #1a3a1a 100%);
    border: 3px solid #3d2060;
    border-radius: 20px;
    padding: 0;
    overflow: hidden;
    position: relative;
    height: 380px;
    box-shadow: 0 0 60px #7c3aed55, inset 0 0 80px #00000055;
}

/* stars */
.stars { position:absolute; width:100%; height:60%; top:0; pointer-events:none; }
.star {
    position: absolute;
    width: 3px; height: 3px;
    background: white;
    border-radius: 50%;
    animation: twinkle 2s infinite alternate;
}
@keyframes twinkle { from{opacity:.2} to{opacity:1} }

/* floor */
.floor {
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 80px;
    background: linear-gradient(180deg, #2d5a1b 0%, #1a3a0a 100%);
    border-top: 4px solid #4a8a2a;
}

/* position labels */
.pos-label {
    position: absolute;
    bottom: 60px;
    font-family: 'Fredoka One', cursive;
    font-size: 1.1rem;
    color: #ffd700;
    text-shadow: 0 0 10px #ffd70088;
}
.pos-a { left: 12%; }
.pos-b { left: 47%; }
.pos-c { left: 78%; }

/* banana hanging */
.banana {
    position: absolute;
    font-size: 3rem;
    top: 18px;
    transition: all 0.6s ease;
    filter: drop-shadow(0 0 12px #ffd70088);
    animation: sway 3s ease-in-out infinite;
}
@keyframes sway {
    0%,100% { transform: rotate(-10deg); }
    50%      { transform: rotate(10deg); }
}
.banana.grabbed { animation: none; filter: drop-shadow(0 0 20px #ffd700cc); }

/* rope */
.rope {
    position: absolute;
    top: 0;
    width: 3px;
    background: repeating-linear-gradient(180deg, #8B6914 0px, #C8930A 6px, #8B6914 12px);
    border-radius: 2px;
    transition: height 0.6s ease;
}

/* box */
.box {
    position: absolute;
    bottom: 78px;
    font-size: 2.4rem;
    transition: left 0.8s cubic-bezier(.34,1.56,.64,1);
    filter: drop-shadow(0 4px 8px #00000088);
}

/* monkey */
.monkey {
    position: absolute;
    bottom: 78px;
    font-size: 2.8rem;
    transition: left 0.8s cubic-bezier(.34,1.56,.64,1), bottom 0.5s ease;
    filter: drop-shadow(0 4px 8px #00000088);
    z-index: 10;
}
.monkey.on-box { bottom: 128px; }
.monkey.celebrating { animation: celebrate 0.5s ease infinite alternate; }
@keyframes celebrate {
    from { transform: translateY(0) rotate(-5deg); }
    to   { transform: translateY(-12px) rotate(5deg); }
}

/* vine decorations */
.vine {
    position: absolute;
    top: 0;
    font-size: 2rem;
    opacity: .45;
    pointer-events: none;
}

/* ---------- log panel ---------- */
.log-panel {
    background: #120720;
    border: 2px solid #3d2060;
    border-radius: 14px;
    padding: 14px 18px;
    height: 380px;
    overflow-y: auto;
    font-family: 'Nunito', monospace;
}
.log-panel h3 {
    font-family: 'Fredoka One', cursive;
    color: #ffd700;
    margin: 0 0 10px;
    font-size: 1.3rem;
}
.log-entry {
    margin: 6px 0;
    padding: 7px 12px;
    border-radius: 8px;
    font-size: .9rem;
    border-left: 4px solid transparent;
    animation: fadeIn .4s ease;
}
@keyframes fadeIn { from{opacity:0;transform:translateX(-10px)} to{opacity:1;transform:none} }
.log-walk  { background:#0d2b1a; border-color:#4ade80; color:#86efac; }
.log-push  { background:#1a1a0d; border-color:#facc15; color:#fde68a; }
.log-climb { background:#0d1a2b; border-color:#60a5fa; color:#bfdbfe; }
.log-grasp { background:#2b0d1a; border-color:#f472b6; color:#fbcfe8; }
.log-goal  { background:#1a2b0d; border-color:#a3e635; color:#d9f99d; font-weight:800; font-size:1rem; }
.log-info  { background:#1a1a2b; border-color:#818cf8; color:#c7d2fe; }

/* ---------- status bar ---------- */
.status-bar {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    margin: 10px 0;
}
.status-pill {
    background: #1e0a40;
    border: 1.5px solid #5b21b6;
    border-radius: 30px;
    padding: 5px 14px;
    font-size: .85rem;
    color: #c4b5fd;
    font-weight: 600;
}
.status-pill span { color: #ffd700; }

/* ---------- buttons ---------- */
div[data-testid="stButton"] button {
    font-family: 'Fredoka One', cursive !important;
    font-size: 1.1rem !important;
    border-radius: 50px !important;
    padding: 10px 28px !important;
    border: none !important;
    cursor: pointer !important;
    transition: transform .15s, box-shadow .15s !important;
}
div[data-testid="stButton"] button:hover {
    transform: scale(1.05) !important;
    box-shadow: 0 0 20px #ffd70066 !important;
}

/* ---------- step card ---------- */
.step-card {
    background: #1e0a40;
    border: 1.5px solid #5b21b6;
    border-radius: 14px;
    padding: 12px 16px;
    margin: 8px 0;
    display: flex;
    align-items: center;
    gap: 12px;
    font-size: .92rem;
    color: #e2d9f3;
    transition: background .3s;
}
.step-card.active  { background: #3b0764; border-color: #a855f7; }
.step-card.done    { background: #0d2b1a; border-color: #4ade80; color: #86efac; }
.step-icon { font-size: 1.5rem; }
.step-num { font-family:'Fredoka One',cursive; color:#7c3aed; font-size:1.1rem; min-width:24px; }
</style>
""", unsafe_allow_html=True)

# ── Session state init ────────────────────────────────────────────────────────
def reset_state():
    st.session_state.monkey_pos = "A"
    st.session_state.box_pos    = "C"
    st.session_state.banana_pos = "B"
    st.session_state.on_box     = False
    st.session_state.has_banana = False
    st.session_state.step       = 0          # 0=idle,1=walked,2=pushed,3=climbed,4=grabbed
    st.session_state.logs       = []
    st.session_state.solved     = False

if "step" not in st.session_state:
    reset_state()

# ── Helpers ───────────────────────────────────────────────────────────────────
POS_CSS = {"A": "10%", "B": "46%", "C": "74%"}   # left offsets for scene
BANANA_POS_CSS = {"A": "11%", "B": "47%", "C": "75%"}
ROPE_POS_CSS   = {"A": "13%", "B": "49%", "C": "77%"}

def add_log(msg, kind="info"):
    st.session_state.logs.append((msg, kind))

def next_step():
    s = st.session_state
    step = s.step
    if step == 0:   # walk to box
        add_log(f"🚶 Monkey walks from {s.monkey_pos} → {s.box_pos}", "walk")
        s.monkey_pos = s.box_pos
        s.step = 1
    elif step == 1: # push box under banana
        add_log(f"📦 Monkey pushes box from {s.box_pos} → {s.banana_pos}", "push")
        s.box_pos    = s.banana_pos
        s.monkey_pos = s.banana_pos
        s.step = 2
    elif step == 2: # climb box
        add_log("🧗 Monkey climbs the box!", "climb")
        s.on_box = True
        s.step   = 3
    elif step == 3: # grasp banana
        add_log("🍌 Monkey grasps the banana!", "grasp")
        s.has_banana = True
        s.step = 4
        add_log("✅  GOAL ACHIEVED — Monkey got the banana! 🎉", "goal")
        s.solved = True

# ── Render scene HTML ─────────────────────────────────────────────────────────
def render_scene():
    s = st.session_state
    monkey_left  = POS_CSS[s.monkey_pos]
    box_left     = POS_CSS[s.box_pos]
    banana_left  = BANANA_POS_CSS[s.banana_pos]
    rope_left    = ROPE_POS_CSS[s.banana_pos]
    monkey_class = ""
    if s.on_box:
        monkey_class += " on-box"
    if s.solved:
        monkey_class += " celebrating"
    banana_top   = "18px"
    rope_height  = "70px"
    banana_emoji = "🍌" if not s.has_banana else "✨"

    # star positions (fixed seed)
    stars_html = ""
    positions = [
        (8,4),(15,12),(22,7),(30,2),(38,9),(45,5),(52,14),(60,3),
        (68,10),(75,6),(82,3),(90,8),(5,18),(25,20),(50,22),(70,16),(88,19)
    ]
    for i,(lft,tp) in enumerate(positions):
        delay = (i * 0.37) % 2
        stars_html += f'<div class="star" style="left:{lft}%;top:{tp}%;animation-delay:{delay}s"></div>'

    html = f"""
    <div class="scene-wrapper">
      <div class="stars">{stars_html}</div>

      <!-- vines -->
      <div class="vine" style="left:2%;top:10%">🌿</div>
      <div class="vine" style="left:90%;top:6%">🌿</div>
      <div class="vine" style="left:60%;top:2%">🍃</div>
      <div class="vine" style="left:35%;top:4%">🌿</div>

      <!-- ceiling rope + banana -->
      <div class="rope" style="left:{rope_left}; height:{rope_height};"></div>
      <div class="banana {('grabbed' if s.has_banana else '')}" style="left:{banana_left}; top:{banana_top};">
        {banana_emoji}
      </div>

      <!-- box -->
      <div class="box" style="left:{box_left};">📦</div>

      <!-- monkey -->
      <div class="monkey {monkey_class}" style="left:{monkey_left};">🐒</div>

      <!-- floor -->
      <div class="floor"></div>

      <!-- position labels -->
      <div class="pos-label pos-a">A</div>
      <div class="pos-label pos-b">B</div>
      <div class="pos-label pos-c">C</div>
    </div>
    """
    return html

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center;padding:16px 0 8px'>
      <span style='font-family:Fredoka One,cursive;font-size:1.6rem;
                   background:linear-gradient(90deg,#ffd700,#ff6b35);
                   -webkit-background-clip:text;-webkit-text-fill-color:transparent'>
        🐒 Problem Info
      </span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='background:#1e0a40;border:1.5px solid #5b21b6;border-radius:14px;
                padding:14px;color:#c4b5fd;font-size:.9rem;line-height:1.7'>
      The <b style='color:#ffd700'>Monkey & Banana</b> problem is a classic
      AI planning puzzle.<br><br>
      🗺️ <b>Positions:</b> A, B, C in a room<br>
      🐒 <b>Monkey</b> starts at <b>A</b><br>
      📦 <b>Box</b> starts at <b>C</b><br>
      🍌 <b>Banana</b> hangs at <b>B</b><br><br>
      The monkey must figure out how to reach the banana by
      <i>walking, pushing the box</i>, and <i>climbing</i>.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style='font-family:Fredoka One,cursive;color:#ffd700;font-size:1.1rem;
                margin-bottom:8px'>📋 Steps Plan</div>
    """, unsafe_allow_html=True)

    steps_info = [
        ("Walk to Box",          "🚶"),
        ("Push Box under Banana","📦"),
        ("Climb the Box",        "🧗"),
        ("Grasp the Banana",     "🍌"),
    ]
    for i, (label, icon) in enumerate(steps_info):
        cur = st.session_state.step
        cls = "done" if cur > i else ("active" if cur == i else "")
        check = "✅" if cur > i else ("▶️" if cur == i else "⬜")
        st.markdown(f"""
        <div class="step-card {cls}">
          <span class="step-num">{i+1}</span>
          <span class="step-icon">{icon}</span>
          <span>{label} {check}</span>
        </div>
        """, unsafe_allow_html=True)

# ── Main layout ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="title-block">
  <h1>🐒 Monkey Banana Problem 🍌</h1>
  <p>An AI Planning Classic — watch the monkey solve it step by step</p>
</div>
""", unsafe_allow_html=True)

# Status pills
s = st.session_state
st.markdown(f"""
<div class="status-bar">
  <div class="status-pill">🐒 Monkey @ <span>{s.monkey_pos}</span></div>
  <div class="status-pill">📦 Box @ <span>{s.box_pos}</span></div>
  <div class="status-pill">🍌 Banana @ <span>{s.banana_pos}</span></div>
  <div class="status-pill">On Box: <span>{'Yes 🎯' if s.on_box else 'No'}</span></div>
  <div class="status-pill">Has Banana: <span>{'Yes 🎉' if s.has_banana else 'No'}</span></div>
</div>
""", unsafe_allow_html=True)

# Scene + Log columns
col_scene, col_log = st.columns([3, 2])

with col_scene:
    st.markdown(render_scene(), unsafe_allow_html=True)

with col_log:
    log_html = '<div class="log-panel"><h3>📜 Action Log</h3>'
    if not st.session_state.logs:
        log_html += '<div class="log-entry log-info">🟣 Press <b>Next Step</b> to begin the adventure…</div>'
    for msg, kind in st.session_state.logs:
        log_html += f'<div class="log-entry log-{kind}">{msg}</div>'
    log_html += '</div>'
    st.markdown(log_html, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Control buttons ───────────────────────────────────────────────────────────
btn1, btn2, btn3, _ = st.columns([1.4, 1.4, 1.4, 3])

with btn1:
    if st.session_state.step < 4:
        if st.button("▶️  Next Step", use_container_width=True):
            next_step()
            st.rerun()
    else:
        st.button("▶️  Next Step", disabled=True, use_container_width=True)

with btn2:
    step_labels = ["Walk to Box","Push Box","Climb Box","Grab Banana","Done!"]
    cur_lbl = step_labels[min(st.session_state.step, 4)]
    if st.session_state.step < 4:
        if st.button(f"⚡ Auto-Solve", use_container_width=True):
            while st.session_state.step < 4:
                next_step()
                time.sleep(0.05)
            st.rerun()
    else:
        st.button("⚡ Auto-Solve", disabled=True, use_container_width=True)

with btn3:
    if st.button("🔄  Reset", use_container_width=True):
        reset_state()
        st.rerun()

# ── Victory banner ────────────────────────────────────────────────────────────
if st.session_state.solved:
    st.markdown("""
    <div style='
        margin-top:16px;
        text-align:center;
        background: linear-gradient(135deg,#1a0a2e,#3b0764,#1a0a2e);
        border: 2px solid #a855f7;
        border-radius: 18px;
        padding: 22px;
        animation: fadeIn .6s ease;
    '>
      <div style='font-family:Fredoka One,cursive;font-size:2.2rem;
                  background:linear-gradient(90deg,#ffd700,#ff6b35,#ff1493);
                  -webkit-background-clip:text;-webkit-text-fill-color:transparent'>
        🎉 Goal Achieved! 🎉
      </div>
      <div style='color:#c4b5fd;margin-top:8px;font-size:1.05rem'>
        The monkey successfully walked, pushed the box, climbed it, and grabbed the banana!<br>
        <b style='color:#ffd700'>Planning problem solved in 4 steps.</b>
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.balloons()