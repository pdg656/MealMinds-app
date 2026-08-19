
import streamlit as st

st.set_page_config(
    page_title="Grocery List | MealMinds",
    page_icon="🛒",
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
        margin-top: 8px;
    }

    .page-text {
        color: #657786;
        font-size: 17px;
        line-height: 1.6;
    }

    .item-card {
        background: #FFFFFF;
        border: 1px solid #E1EBF0;
        border-radius: 15px;
        padding: 14px;
        margin-bottom: 8px;
    }

    .item-name {
        color: #0B1F3A;
        font-size: 16px;
        font-weight: 700;
    }

    .price {
        color: #657786;
        font-size: 13px;
        line-height: 1.6;
    }

    .category {
        color: #0B1F3A;
        font-size: 22px;
        font-weight: 800;
        margin-top: 25px;
        margin-bottom: 10px;
    }

    .total-card {
        background: #FFF9F0;
        border: 1px solid #F2E5CC;
        border-radius: 18px;
        padding: 20px;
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
# GROCERY DATA
# ============================================================

if "grocery_items" not in st.session_state:

    st.session_state.grocery_items = {
        "Produce": [
            ("Apples", 2.00, 3.50),
            ("Bananas", 1.50, 2.50),
            ("Oranges", 3.00, 4.50),
            ("Avocados", 1.50, 2.25),
            ("Bell peppers", 1.20, 1.80),
            ("Broccoli", 2.00, 3.25),
            ("Limes", 0.50, 0.75),
            ("Onions", 1.50, 2.25),
            ("Spinach", 2.50, 3.75),
        ],

        "Protein": [
            ("Chicken breast", 6.00, 8.50),
            ("Ground turkey", 5.50, 7.50),
            ("Eggs", 3.50, 5.50),
            ("Tofu", 2.50, 3.75),
        ],

        "Dairy": [
            ("Milk", 4.00, 6.00),
            ("Greek yogurt", 4.50, 6.50),
            ("Cheese", 3.50, 5.00),
        ],

        "Pantry": [
            ("Rice", 3.50, 4.75),
            ("Pasta", 2.00, 3.00),
            ("Peanut butter", 3.50, 5.00),
            ("Soy sauce", 2.50, 3.50),
            ("Coconut milk", 2.00, 3.00),
            ("Tortillas", 2.50, 4.00),
        ],
    }

# ============================================================
# PAGE HEADER
# ============================================================

st.markdown(
    '<div class="eyebrow">GROCERY LIST</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="page-title">Shop smarter 🛒</div>',
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="page-text">
        Everything you need for your meals, organized by category.
        Select the items you plan to purchase to see your total.
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================
# ADD ITEM
# ============================================================

st.markdown("## Add an item")

col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    new_item = st.text_input(
        "Item",
        placeholder="e.g. Apples",
    )

with col2:
    regular_price = st.number_input(
        "Regular price",
        min_value=0.0,
        value=2.50,
        step=0.25,
    )

with col3:
    organic_price = st.number_input(
        "Organic price",
        min_value=0.0,
        value=3.50,
        step=0.25,
    )

category_choice = st.selectbox(
    "Category",
    [
        "Produce",
        "Protein",
        "Dairy",
        "Pantry",
        "Frozen",
        "Snacks",
        "Beverages",
        "Other",
    ],
)

if st.button(
    "➕ Add to Grocery List",
    type="primary",
):

    if new_item.strip():

        if category_choice not in st.session_state.grocery_items:
            st.session_state.grocery_items[category_choice] = []

        st.session_state.grocery_items[category_choice].append(
            (
                new_item.strip(),
                regular_price,
                organic_price,
            )
        )

        st.success(
            f"{new_item.strip()} added to {category_choice}."
        )

        st.rerun()

    else:
        st.warning("Please enter an item first.")

# ============================================================
# SHOPPING LIST
# ============================================================

st.markdown("## Your shopping list")

selected_regular_total = 0.0
selected_organic_total = 0.0
selected_items = 0

total_items = 0

for category, items in st.session_state.grocery_items.items():

    if not items:
        continue

    st.markdown(
        f'<div class="category">{category}</div>',
        unsafe_allow_html=True,
    )

    for index, (item, regular, organic) in enumerate(items):

        total_items += 1

        checkbox_key = f"selected_{category}_{index}_{item}"

        col1, col2, col3 = st.columns(
            [0.12, 1.5, 1]
        )

        with col1:

            selected = st.checkbox(
                "",
                key=checkbox_key,
            )

        with col2:

            st.markdown(
                f"""
                <div class="item-card">
                    <div class="item-name">
                        {item}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with col3:

            st.markdown(
                f"""
                <div class="item-card">
                    <div class="price">
                        Regular:
                        <b>${regular:.2f}</b>
                        <br>
                        Organic:
                        <b>${organic:.2f}</b>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        # ====================================================
        # ONLY COUNT CHECKED ITEMS
        # ====================================================

        if selected:

            selected_items += 1

            selected_regular_total += regular

            selected_organic_total += organic

# ============================================================
# DYNAMIC TOTAL
# ============================================================

st.markdown("## Selected items")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Selected items",
        selected_items,
    )

with col2:

    st.metric(
        "Regular total",
        f"${selected_regular_total:.2f}",
    )

with col3:

    st.metric(
        "Organic total",
        f"${selected_organic_total:.2f}",
    )

# ============================================================
# TOTAL MESSAGE
# ============================================================

if selected_items == 0:

    st.info(
        "🛒 Select items from your grocery list to calculate your total."
    )

else:

    st.success(
        f"💰 You selected {selected_items} item"
        f"{'s' if selected_items != 1 else ''}. "
        f"Your regular-price total is "
        f"${selected_regular_total:.2f}."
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

