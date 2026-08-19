import streamlit as st

st.set_page_config(
    page_title="MealMinds",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# STYLING
# ============================================================

st.markdown(
    """
    <style>
    .stApp {
        background-color: #F5F9FC;
    }

    .block-container {
        max-width: 1150px;
        padding-top: 4rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebarNav"] {
        display: none !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #FFFFFF;
        border-right: 1px solid #E1EBF0;
    }

    section[data-testid="stSidebar"] .stButton > button {
        width: 100%;
        border: none;
        background: transparent;
        color: #334E68;
        text-align: left;
        padding: 11px 14px;
        border-radius: 12px;
        font-size: 15px;
        font-weight: 600;
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        background: #F5F9FC;
        color: #B27A25;
    }

    .sidebar-brand {
        text-align: center;
        padding: 10px 5px 25px;
    }

    .sidebar-logo {
        font-size: 38px;
    }

    .sidebar-name {
        color: #0B1F3A;
        font-size: 24px;
        font-weight: 850;
    }

    .sidebar-tagline {
        color: #657786;
        font-size: 13px;
    }

    .menu-title {
        color: #B27A25;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.5px;
        margin-bottom: 10px;
    }

    .eyebrow {
        color: #B27A25;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 1.5px;
    }

    .main-title {
        color: #0B1F3A;
        font-size: 42px;
        font-weight: 850;
        margin-top: 8px;
    }

    .subtitle {
        color: #657786;
        font-size: 18px;
        line-height: 1.6;
        max-width: 750px;
        margin-bottom: 30px;
    }

    .card {
        background-color: #FFFFFF;
        border: 1px solid #E1EBF0;
        border-radius: 20px;
        padding: 25px;
        min-height: 215px;
    }

    .card-icon {
        font-size: 34px;
    }

    .card-title {
        color: #0B1F3A;
        font-size: 21px;
        font-weight: 800;
        margin-top: 12px;
    }

    .card-text {
        color: #657786;
        margin-top: 8px;
        line-height: 1.6;
    }

    .tip {
        background-color: #FFF9F0;
        border: 1px solid #F2E5CC;
        border-radius: 16px;
        padding: 18px 22px;
        color: #657786;
        margin-top: 30px;
    }

    .footer {
        text-align: center;
        color: #8A99A8;
        font-size: 13px;
        margin-top: 45px;
        line-height: 1.7;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

pages = {
    "🏠 Home": None,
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

        if st.button(
            label,
            key=f"nav_{label}",
            use_container_width=True,
        ):

            # Home is already the current page.
            # Do not use st.switch_page() for it.
            if target is None:
                st.rerun()

            # All other pages use their actual page file.
            else:
                st.switch_page(target)


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="eyebrow">YOUR PERSONAL MEAL COMPANION</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="main-title">Welcome to MealMinds 👋</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="subtitle">
        Your meals, your schedule, and your budget —
        thoughtfully brought together in one simple place.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# FEATURE CARDS
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="card">
            <div class="card-icon">✨</div>
            <div class="card-title">Personalized</div>
            <div class="card-text">
                Get meal ideas based on your preferences,
                schedule, dietary needs, and budget.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        """
        <div class="card">
            <div class="card-icon">💰</div>
            <div class="card-title">Budget Friendly</div>
            <div class="card-text">
                Plan meals around your weekly food budget
                and make every grocery trip count.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        """
        <div class="card">
            <div class="card-icon">🛒</div>
            <div class="card-title">Smarter Shopping</div>
            <div class="card-text">
                Build an organized grocery list with
                regular and organic price comparisons.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# GET STARTED
# ============================================================

st.markdown(
    """
    <div class="tip">
        💡 <strong>Get started:</strong>
        Explore AI Recommendations or build your Grocery List.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# QUICK ACTIONS
# ============================================================

st.subheader("Quick Actions")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button(
        "✨ Get AI Recommendations",
        use_container_width=True,
        type="primary",
    ):
        st.switch_page("pages/AI_Recommendations.py")

with col2:
    if st.button(
        "🛒 Open Grocery List",
        use_container_width=True,
    ):
        st.switch_page("pages/Grocery_List.py")

with col3:
    if st.button(
        "🍳 View Recipe",
        use_container_width=True,
    ):
        st.switch_page("pages/Recipe_Details.py")


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        MealMinds • Personalized meals for student life<br>
        Eat better. Spend smarter. Stress less.
    </div>
    """,
    unsafe_allow_html=True,
)