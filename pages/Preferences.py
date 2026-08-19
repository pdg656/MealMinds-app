import streamlit as st

st.set_page_config(
    page_title="Preferences | MealMinds",
    page_icon="⚙️",
    layout="wide",
)

st.markdown(
    """
<style>
.stApp{background:#F5F9FC;}
.block-container {
    max-width: 1150px;
    padding-top: 4rem;
    padding-bottom: 3rem;
}
[data-testid="stSidebarNav"]{display:none!important;}

section[data-testid="stSidebar"]{
    background:#FFFFFF;
    border-right:1px solid #E1EBF0;
}

.sidebar-brand{text-align:center;padding:10px 5px 25px;}
.sidebar-logo{font-size:38px;}
.sidebar-name{color:#0B1F3A;font-size:24px;font-weight:850;}
.sidebar-tagline{color:#657786;font-size:13px;}
.menu-title{color:#B27A25;font-size:11px;font-weight:800;letter-spacing:1.5px;margin-bottom:10px;}

section[data-testid="stSidebar"] .stButton>button{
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

section[data-testid="stSidebar"] .stButton>button:hover{
    background:#F5F9FC;
    color:#B27A25;
}

.eyebrow{color:#B27A25;font-size:12px;font-weight:800;letter-spacing:1.5px;}
.title{color:#0B1F3A;font-size:38px;font-weight:850;}
.text{color:#657786;font-size:17px;line-height:1.6;}
</style>
""",
    unsafe_allow_html=True,
)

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
            <div class="sidebar-tagline">Your personal meal companion</div>
        </div>
        <div class="menu-title">MENU</div>
        """,
        unsafe_allow_html=True,
    )

    for label, target in pages.items():
        if st.button(label, key=f"nav_{target}"):
            st.switch_page(target)

st.markdown(
    """
<div class="eyebrow">PREFERENCES</div>
<div class="title">Make MealMinds yours ⚙️</div>
<div class="text">
Tell us what you like so your recommendations feel personal.
</div>
""",
    unsafe_allow_html=True,
)

st.write("")

st.multiselect(
    "Dietary preferences",
    [
        "High protein",
        "Vegetarian",
        "Vegan",
        "Gluten-free",
        "Dairy-free",
        "Low sodium",
    ],
)

st.multiselect(
    "Favorite cuisines",
    [
        "Asian",
        "Mediterranean",
        "Mexican",
        "Italian",
        "American",
        "Indian",
    ],
)

st.slider(
    "Preferred cooking time",
    10,
    90,
    30,
    step=5,
    format="%d minutes",
)

st.selectbox(
    "Cooking skill level",
    [
        "Beginner",
        "Intermediate",
        "Advanced",
    ],
)

if st.button("Save Preferences", type="primary"):
    st.success("Preferences saved!")