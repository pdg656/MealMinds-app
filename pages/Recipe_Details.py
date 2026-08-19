import streamlit as st

st.set_page_config(
    page_title="Recipe Details | MealMinds",
    page_icon="🍳",
    layout="wide",
)

# ============================================================
# RECIPE DATA
# ============================================================

recipes = {
    "Chicken Teriyaki Rice Bowl": {
        "icon": "🍗",
        "description": "A quick, balanced meal designed for busy students.",
        "time": "20 min",
        "cost": "$6",
        "nutrition": "High Protein",
        "ingredients": [
            "1 chicken breast",
            "1 cup cooked rice",
            "1/2 cup broccoli",
            "2 tbsp teriyaki sauce",
            "1 tsp sesame oil",
            "Green onions",
            "Sesame seeds",
        ],
        "instructions": [
            "Cook the rice.",
            "Cut chicken into small pieces.",
            "Cook chicken until fully cooked.",
            "Add broccoli and cook for 3–4 minutes.",
            "Add teriyaki sauce.",
            "Serve over rice.",
            "Top with green onions and sesame seeds.",
        ],
        "tip": "You can substitute brown rice for white rice, or use tofu instead of chicken.",
    },

    "Chicken Caesar Wrap": {
        "icon": "🌯",
        "description": "An easy lunch that's perfect for busy days.",
        "time": "15 min",
        "cost": "$5",
        "nutrition": "High Protein",
        "ingredients": [
            "1 large tortilla",
            "1 chicken breast",
            "1/2 cup romaine lettuce",
            "2 tbsp Caesar dressing",
            "2 tbsp Parmesan cheese",
            "Black pepper",
        ],
        "instructions": [
            "Cook the chicken until fully cooked.",
            "Slice the chicken into small pieces.",
            "Wash and chop the romaine lettuce.",
            "Place lettuce and chicken on the tortilla.",
            "Add Caesar dressing and Parmesan cheese.",
            "Season with black pepper.",
            "Wrap tightly and serve.",
        ],
        "tip": "Use leftover cooked chicken to make this recipe even faster.",
    },

    "Veggie Pasta": {
        "icon": "🍝",
        "description": "A simple and affordable vegetable pasta.",
        "time": "25 min",
        "cost": "$4",
        "nutrition": "Balanced",
        "ingredients": [
            "2 cups pasta",
            "1/2 cup broccoli",
            "1/2 cup bell peppers",
            "1/2 cup spinach",
            "1/2 cup pasta sauce",
            "1 tbsp olive oil",
            "Parmesan cheese",
        ],
        "instructions": [
            "Boil water and cook the pasta.",
            "Chop the vegetables into small pieces.",
            "Heat olive oil in a pan.",
            "Cook the broccoli and bell peppers.",
            "Add spinach and cook until wilted.",
            "Add pasta sauce and stir.",
            "Mix the cooked pasta into the sauce and vegetables.",
            "Top with Parmesan cheese and serve.",
        ],
        "tip": "Use whatever vegetables you already have in your refrigerator.",
    },

    "Breakfast Burrito": {
        "icon": "🌯",
        "description": "A filling breakfast packed with protein.",
        "time": "15 min",
        "cost": "$4",
        "nutrition": "High Protein",
        "ingredients": [
            "1 large tortilla",
            "2 eggs",
            "1/4 cup shredded cheese",
            "1/4 cup black beans",
            "1/4 cup diced tomatoes",
            "1/4 avocado",
            "Salsa",
        ],
        "instructions": [
            "Scramble the eggs in a pan.",
            "Warm the tortilla.",
            "Add scrambled eggs to the tortilla.",
            "Add black beans, tomatoes, cheese, and avocado.",
            "Add salsa to taste.",
            "Fold the sides of the tortilla inward.",
            "Roll the burrito tightly and serve.",
        ],
        "tip": "Make several burritos at once and refrigerate them for quick breakfasts.",
    },

    "Salmon Rice Bowl": {
        "icon": "🍣",
        "description": "A nutritious rice bowl with salmon and vegetables.",
        "time": "25 min",
        "cost": "$8",
        "nutrition": "High Protein",
        "ingredients": [
            "1 salmon fillet",
            "1 cup cooked rice",
            "1/2 cup broccoli",
            "1/2 avocado",
            "1 tbsp soy sauce",
            "1 tsp sesame oil",
            "Green onions",
            "Sesame seeds",
        ],
        "instructions": [
            "Cook the rice.",
            "Season the salmon.",
            "Cook the salmon until fully cooked.",
            "Steam or sauté the broccoli.",
            "Place rice into a bowl.",
            "Add salmon, broccoli, and avocado.",
            "Drizzle with soy sauce and sesame oil.",
            "Top with green onions and sesame seeds.",
        ],
        "tip": "You can replace salmon with canned tuna for a more budget-friendly option.",
    },

    "Peanut Butter Banana Toast": {
        "icon": "🍌",
        "description": "A quick and inexpensive breakfast or snack.",
        "time": "5 min",
        "cost": "$2",
        "nutrition": "Quick Energy",
        "ingredients": [
            "2 slices whole wheat bread",
            "2 tbsp peanut butter",
            "1 banana",
            "1 tsp honey",
            "Cinnamon",
        ],
        "instructions": [
            "Toast the bread.",
            "Spread peanut butter evenly over the toast.",
            "Slice the banana.",
            "Place banana slices on top.",
            "Drizzle with honey.",
            "Sprinkle with cinnamon.",
            "Serve immediately.",
        ],
        "tip": "Use Greek yogurt on the side if you want extra protein.",
    },
}

# ============================================================
# SELECTED RECIPE
# ============================================================

if "selected_recipe" not in st.session_state:
    st.session_state.selected_recipe = "Chicken Teriyaki Rice Bowl"

selected_recipe = st.session_state.selected_recipe

if selected_recipe not in recipes:
    selected_recipe = "Chicken Teriyaki Rice Bowl"
    st.session_state.selected_recipe = selected_recipe

recipe = recipes[selected_recipe]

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
        background-color: #F5F9FC;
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

    .recipe-description {
        color: #657786;
        font-size: 17px;
        line-height: 1.6;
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
# RECIPE HEADER
# ============================================================

st.markdown(
    '<div class="eyebrow">RECIPE DETAILS</div>',
    unsafe_allow_html=True,
)

st.title(
    f"{recipe['icon']} {selected_recipe}"
)

st.markdown(
    f"""
    <div class="recipe-description">
        {recipe["description"]}
    </div>
    """,
    unsafe_allow_html=True,
)

st.divider()

# ============================================================
# STATS
# ============================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "⏱️ Prep + Cook Time",
        recipe["time"],
    )

with col2:
    st.metric(
        "💰 Estimated Cost",
        recipe["cost"],
    )

with col3:
    st.metric(
        "💪 Nutrition Focus",
        recipe["nutrition"],
    )

# ============================================================
# INGREDIENTS
# ============================================================

st.markdown("## 🥕 Ingredients")

for ingredient in recipe["ingredients"]:
    st.markdown(f"- {ingredient}")

# ============================================================
# INSTRUCTIONS
# ============================================================

st.markdown("## 👩‍🍳 Instructions")

for number, instruction in enumerate(
    recipe["instructions"],
    start=1,
):
    st.markdown(
        f"**{number}.** {instruction}"
    )

# ============================================================
# RECIPE TIP
# ============================================================

st.markdown("## 💡 Recipe Tip")

st.info(recipe["tip"])

# ============================================================
# ACTIONS
# ============================================================

st.markdown("## Quick Actions")

col1, col2 = st.columns(2)

with col1:
    if st.button(
        "📖 Back to Recipes",
        use_container_width=True,
    ):
        st.switch_page("pages/Recipes.py")

with col2:
    if st.button(
        "🛒 Go to Grocery List",
        use_container_width=True,
    ):
        st.switch_page("pages/Grocery_List.py")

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