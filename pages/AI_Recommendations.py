import streamlit as st

st.set_page_config(
    page_title="AI Recommendations | MealMinds",
    page_icon="✨",
    layout="wide",
)

# ============================================================
# STYLE
# ============================================================

st.markdown(
    """
<style>
.stApp {
    background:#F5F9FC;
}

.block-container {
    max-width: 1150px;
    padding-top: 4rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebarNav"] {
    display:none !important;
}

section[data-testid="stSidebar"] {
    background:#FFFFFF;
    border-right:1px solid #E1EBF0;
}

.sidebar-brand {
    text-align:center;
    padding:10px 5px 25px;
}

.sidebar-logo {
    font-size:38px;
}

.sidebar-name {
    color:#0B1F3A;
    font-size:24px;
    font-weight:850;
}

.sidebar-tagline {
    color:#657786;
    font-size:13px;
}

.menu-title {
    color:#B27A25;
    font-size:11px;
    font-weight:800;
    letter-spacing:1.5px;
    margin-bottom:10px;
}

section[data-testid="stSidebar"] .stButton > button {
    width:100%;
    border:none;
    background:transparent;
    color:#334E68;
    text-align:left;
    padding:11px 14px;
    border-radius:12px;
    font-size:15px;
    font-weight:600;
}

section[data-testid="stSidebar"] .stButton > button:hover {
    background:#F5F9FC;
    color:#B27A25;
}

.eyebrow {
    color:#B27A25;
    font-size:12px;
    font-weight:800;
    letter-spacing:1.5px;
}

.hero-title {
    color:#0B1F3A;
    font-size:38px;
    font-weight:850;
}

.hero-text {
    color:#657786;
    font-size:17px;
    line-height:1.6;
}

.card {
    background:white;
    border:1px solid #E1EBF0;
    border-radius:18px;
    padding:24px;
    margin-bottom:18px;
}

.card-title {
    color:#0B1F3A;
    font-size:20px;
    font-weight:800;
}

.card-text {
    color:#657786;
    line-height:1.6;
}
</style>
""",
    unsafe_allow_html=True,
)

# ============================================================
# SIDEBAR
# ============================================================

pages = {
    "🏠 Home": "streamlit_app.py",
    "✨ AI Recommendations": "pages/AI_Recommendations.py",
    "💰 Budget": "pages/Budget.py",
    "🛒 Grocery List": "pages/Grocery_List.py",
    "📅 Meal Planner": "pages/Meal_Planner.py",
    "⚙️ Preferences": "pages/Preferences.py",
    "👤 Profile": "pages/Profile.py",
    "🍳 Recipe Details": "pages/Recipe_Details.py",
    "📖 Recipes": "pages/Recipes.py",
    "🔧 Settings": "pages/Settings.py",
}

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-logo">🍽️</div>
            <div class="sidebar-name">MealMinds</div>
            <div class="sidebar-tagline">
                Your personal meal companion
            </div>
        </div>
        <div class="menu-title">MENU</div>
        """,
        unsafe_allow_html=True,
    )

    for label, target in pages.items():
        if st.button(label, key=f"nav_{target}"):
            st.switch_page(target)

# ============================================================
# CONTENT
# ============================================================

st.markdown(
    """
<div class="eyebrow">MEALMINDS AI</div>

<div class="hero-title">
    Your meals, intelligently personalized ✨
</div>

<div class="hero-text">
    Tell MealMinds about your week and we'll help you find
    meals that fit your schedule, preferences, and budget.
</div>
""",
    unsafe_allow_html=True,
)

st.write("")

st.markdown("### Tell MealMinds about your week")

busy = st.slider(
    "How busy is your week?",
    1,
    10,
    7,
)

budget = st.slider(
    "Weekly food budget",
    20,
    100,
    50,
    format="$%d",
)

goal = st.selectbox(
    "What's your main goal?",
    [
        "Save money",
        "Eat healthier",
        "High protein",
        "Save time",
        "Try new meals",
    ],
)

st.markdown("### Dietary preferences")

dietary = st.multiselect(
    "Choose any that apply",
    [
        "High protein",
        "Vegetarian",
        "Vegan",
        "Gluten-free",
        "Dairy-free",
        "Low calorie",
    ],
)

st.markdown("### Favorite cuisines")

cuisines = st.multiselect(
    "Choose your favorites",
    [
        "Asian",
        "Mediterranean",
        "Mexican",
        "Italian",
        "American",
        "Indian",
    ],
)

if st.button("✨ Generate Recommendations", type="primary"):
    st.success(
        f"Your recommendations are being personalized around "
        f"a ${budget} budget, a busy-week score of {busy}/10, "
        f"and your goal to {goal.lower()}."
    )

st.markdown(
    """
<div class="card">
    <div class="card-title">
        MealMinds AI • Personalized around your real life.
    </div>
    <div class="card-text">
        Your preferences can be used to build meals that fit
        your schedule, budget, and dietary needs.
    </div>
</div>
""",
    unsafe_allow_html=True,
)