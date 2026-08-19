import streamlit as st

st.set_page_config(
    page_title="Recipes | MealMinds",
    page_icon="📖",
    layout="wide",
)

# ============================================================
# STYLING
# ============================================================

st.markdown(
    """
    <style>
    .stApp {
        background: #F5F9FC;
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
        background: #FFFFFF;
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

    .page-title {
        color: #0B1F3A;
        font-size: 38px;
        font-weight: 850;
    }

    .page-text {
        color: #657786;
        font-size: 17px;
        line-height: 1.6;
        margin-bottom: 30px;
    }

    .recipe-box {
        background: #FFFFFF;
        border: 1px solid #E1EBF0;
        border-radius: 20px;
        padding: 24px;
        min-height: 250px;
    }

    .recipe-icon {
        font-size: 42px;
    }

    .recipe-name {
        color: #0B1F3A;
        font-size: 21px;
        font-weight: 800;
        margin-top: 10px;
    }

    .recipe-info {
        color: #657786;
        font-size: 14px;
        line-height: 1.6;
        margin-top: 8px;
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

        if st.button(
            label,
            key=f"nav_{target}",
            use_container_width=True,
        ):
            st.switch_page(target)

# ============================================================
# RECIPE DATA
# ============================================================

recipes = [
    {
        "name": "Chicken Teriyaki Rice Bowl",
        "icon": "🍗",
        "time": "20 min",
        "cost": "$6",
        "description": "A quick, balanced high-protein meal.",
    },
    {
        "name": "Chicken Caesar Wrap",
        "icon": "🌯",
        "time": "15 min",
        "cost": "$5",
        "description": "An easy lunch that's perfect for busy days.",
    },
    {
        "name": "Veggie Pasta",
        "icon": "🍝",
        "time": "25 min",
        "cost": "$4",
        "description": "A simple and affordable vegetable pasta.",
    },
    {
        "name": "Breakfast Burrito",
        "icon": "🌯",
        "time": "15 min",
        "cost": "$4",
        "description": "A filling breakfast packed with protein.",
    },
    {
        "name": "Salmon Rice Bowl",
        "icon": "🍣",
        "time": "25 min",
        "cost": "$8",
        "description": "A nutritious rice bowl with salmon and vegetables.",
    },
    {
        "name": "Peanut Butter Banana Toast",
        "icon": "🍌",
        "time": "5 min",
        "cost": "$2",
        "description": "A quick and inexpensive breakfast or snack.",
    },
]

# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="eyebrow">RECIPES</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="page-title">Find your next meal 📖</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="page-text">
        Browse simple, affordable recipes designed for student life.
        Click a recipe to view the full recipe and instructions.
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# RECIPE CARDS
# ============================================================

for start in range(0, len(recipes), 3):

    columns = st.columns(3)

    for column, recipe in zip(
        columns,
        recipes[start:start + 3],
    ):

        with column:

            # Card
            with st.container(border=True):

                st.markdown(
                    f"# {recipe['icon']}"
                )

                st.markdown(
                    f"### {recipe['name']}"
                )

                st.write(
                    f"⏱️ **{recipe['time']}**   •   "
                    f"💰 **{recipe['cost']}**"
                )

                st.write(
                    recipe["description"]
                )

                st.write("")

                # View recipe button
                if st.button(
                    "View Recipe →",
                    key=f"view_{recipe['name']}",
                    use_container_width=True,
                ):

                    st.session_state.selected_recipe = (
                        recipe["name"]
                    )

                    st.switch_page(
                        "pages/Recipe_Details.py"
                    )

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