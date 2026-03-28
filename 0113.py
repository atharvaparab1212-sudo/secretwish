import streamlit as st
import streamlit.components.v1 as components

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Happy Birthday Aru ❤️",
    page_icon="🎂",
    layout="wide"
)

# ---------------- SESSION STATES ----------------
if "show_surprise" not in st.session_state:
    st.session_state.show_surprise = False

if "show_message" not in st.session_state:
    st.session_state.show_message = False

# ---------------- CUSTOM CSS ----------------
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #800080, #ee9ca7, #fad0c4);
        background-size: 400% 400%;
        animation: gradientBG 12s ease infinite;
        font-family: 'Segoe UI', sans-serif;
    }

    @keyframes gradientBG {
        0% {background-position: 0% 50%;}
        50% {background-position: 100% 50%;}
        100% {background-position: 0% 50%;}
    }

    .main-title {
        text-align: center;
        font-size: 60px;
        font-weight: bold;
        color: white;
        text-shadow: 3px 3px 10px rgba(0,0,0,0.25);
        margin-top: 40px;
        animation: glow 2s infinite alternate;
    }

    @keyframes glow {
        from {text-shadow: 0 0 10px #fff, 0 0 20px #ff4da6;}
        to {text-shadow: 0 0 20px #fff, 0 0 40px #ff1a75;}
    }

    .subtitle {
        text-align: center;
        font-size: 24px;
        color: white;
        margin-bottom: 30px;
    }

    .message-box {
        background: rgba(255, 255, 255, 0.18);
        padding: 30px;
        border-radius: 25px;
        backdrop-filter: blur(14px);
        box-shadow: 0 8px 30px rgba(0,0,0,0.15);
        color: white;
        font-size: 22px;
        line-height: 1.9;
        text-align: center;
        margin-top: 30px;
        border: 1px solid rgba(255,255,255,0.3);
    }

    .birthday-box {
        background: rgba(255,255,255,0.18);
        padding: 25px;
        border-radius: 25px;
        text-align: center;
        color: white;
        font-size: 30px;
        font-weight: bold;
        box-shadow: 0 8px 25px rgba(0,0,0,0.18);
        margin-top: 20px;
    }

    .footer-love {
        text-align: center;
        color: white;
        font-size: 20px;
        margin-top: 50px;
        font-weight: bold;
    }

    div.stButton > button {
        display: block;
        margin: auto;
        background: linear-gradient(45deg, #ff4da6, #ff1a75);
        color: white;
        border: none;
        padding: 0.8em 2em;
        font-size: 22px;
        border-radius: 40px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.2);
        transition: 0.3s ease-in-out;
    }

    div.stButton > button:hover {
        transform: scale(1.08);
        background: linear-gradient(45deg, #ff1a75, #ff66b2);
    }

    /* -------- TYPING ANIMATION -------- */
    .typing {
        overflow: hidden;
        white-space: nowrap;
        border-right: 3px solid white;
        width: 0;
        animation: typing 6s steps(80, end) forwards, blink 0.8s infinite;
        font-size: 24px;
        margin-bottom: 20px;
    }

    @keyframes typing {
        from { width: 0 }
        to { width: 100% }
    }

    @keyframes blink {
        50% { border-color: transparent }
    }

    </style>
""", unsafe_allow_html=True)

# ---------------- BALLOONS ANIMATION ----------------
balloons_html = """
<div class="balloon-container">
    <div class="balloon red"></div>
    <div class="balloon blue"></div>
    <div class="balloon green"></div>
    <div class="balloon yellow"></div>
    <div class="balloon pink"></div>
</div>

<style>
.balloon-container {
    position: fixed;
    width: 100%;
    height: 100%;
    overflow: hidden;
    top: 0;
    left: 0;
    pointer-events: none;
    z-index: 0;
}

.balloon {
    width: 70px;
    height: 90px;
    border-radius: 50%;
    position: absolute;
    bottom: -150px;
    animation: floatUp 10s infinite ease-in;
}

.balloon::after {
    content: "";
    width: 2px;
    height: 80px;
    background: white;
    position: absolute;
    left: 50%;
    top: 90px;
}

.red { background: #ff4d4d; left: 10%; animation-delay: 0s; }
.blue { background: #4da6ff; left: 30%; animation-delay: 2s; }
.green { background: #66cc66; left: 50%; animation-delay: 4s; }
.yellow { background: #ffd11a; left: 70%; animation-delay: 1s; }
.midnigth blue { background: #191970; left: 85%; animation-delay: 3s; }

@keyframes floatUp {
    0% { transform: translateY(0) rotate(0deg); opacity: 0.9; }
    100% { transform: translateY(-120vh) rotate(20deg); opacity: 0; }
}
</style>
"""

# ---------------- FRONT PAGE ----------------
if not st.session_state.show_surprise:
    st.markdown('<div class="main-title">🎀 Surprise 🎀</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">A magical surprise made especially for <b>Aru</b> 💖</div>', unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    if st.button("🎁 Click for Surprise"):
        st.session_state.show_surprise = True
        st.rerun()

# ---------------- SECOND PAGE ----------------
else:
    components.html(balloons_html, height=0)

    st.markdown('<div class="main-title">🎂 Happy Birthday, Aru ❤️</div>', unsafe_allow_html=True)
    st.markdown('<div class="birthday-box">✨ Today is your special day ✨</div>', unsafe_allow_html=True)

    st.balloons()

    st.markdown("<br>", unsafe_allow_html=True)

    if not st.session_state.show_message:
        if st.button("💌 Open Special Message"):
            st.session_state.show_message = True
            st.rerun()

    # ---------------- MESSAGE WITH TYPING ----------------
    if st.session_state.show_message:
        st.markdown("""
        <div class="message-box">

        <div class="typing">💖 Happy Birthday, my Aru ❤️🎂</div>

        <p class="typing" style="animation-delay: 2s;">
        Today is all about celebrating the most beautiful person in my life — you 💖
        </p>

        <p class="typing" style="animation-delay: 6s;">
        You are my happiness, my peace, and my favorite person ❤️
        </p>

        <p class="typing" style="animation-delay: 10s;">
        I pray this year brings you endless happiness, success, laughter, and all the love your heart deserves.❤️
        </p>
    
        <p class="typing" style="animation-delay: 14s;">
        no matter what happens, I’ll always be here — loving you, supporting you, and making you smile. 💕 🌸
        </p>

        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="footer-love">Made with ❤️ only for Aru</div>', unsafe_allow_html=True)
