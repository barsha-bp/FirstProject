# app.py — Health & Fitness Manager (Nationality-aware swaps, unique keys)
# ---------------------------------------------------------------------
# Full Streamlit app — nationality-aware meal swaps, prep steps, unique widget keys

import streamlit as st
import pandas as pd
import numpy as np
import random
import re
from typing import List, Dict

# =========================
# -------- Constants -------
# =========================
APP_TITLE = "💪 Health & Fitness Manager — Nationality-aware Swaps (Pro)"

GOALS = ["Maintain", "Lose fat", "Gain muscle/weight"]

ACTIVITY_FACTORS = {
    "Sedentary (desk, little exercise)": 1.2,
    "Lightly active (1-3x/wk)": 1.375,
    "Moderately active (3-5x/wk)": 1.55,
    "Very active (6-7x/wk)": 1.725,
    "Athlete/physical job": 1.9,
}

MACRO_PRESETS = {
    "Balanced": (0.30, 0.40, 0.30),
    "Low Carb": (0.35, 0.25, 0.40),
    "High Carb": (0.25, 0.55, 0.20),
}

QUOTES = [
    "Consistency is key! 💪",
    "Small steps every day lead to big results!",
    "Eat smart, move smart, stay strong!",
    "Your health is your wealth!",
    "Progress, not perfection!"
]

WORKOUT_OPTIONS = [
    "Rest",
    "Pilates (core) — 30 min",
    "Pilates (full body) — 45 min",
    "Cardio (run) — 30 min",
    "Cardio (HIIT) — 20 min",
    "Strength — Upper — 45 min",
    "Strength — Lower — 45 min",
    "Mobility & Stretch — 20 min",
    "Walking — 45 min",
]

NATIONALITIES = ["Global", "Nepali", "Indian", "Western", "Mediterranean"]

# -------- Sample Recipe Database (includes cuisine + prep steps) --------
RECIPES = [
    {"name": "Dal Bhat", "p": 18, "c": 90, "f": 15, "fiber": 12, "kcal": 600, "cat": "Lunch", "veg": True, "cuisine": "Nepali",
     "prep": "Boil lentils with turmeric and salt; cook rice separately; prepare a simple vegetable curry; serve together."},
    {"name": "Momo (Chicken)", "p": 25, "c": 60, "f": 18, "fiber": 3, "kcal": 500, "cat": "Dinner", "veg": False, "cuisine": "Nepali",
     "prep": "Make dough wrappers; mix minced chicken with aromatics; fill and steam for 10-15 minutes; serve with chutney."},
    {"name": "Paneer Curry with Roti", "p": 22, "c": 60, "f": 16, "fiber": 6, "kcal": 480, "cat": "Lunch", "veg": True, "cuisine": "Indian",
     "prep": "Sauté onions & tomatoes with spices; add paneer cubes and simmer; serve with warm roti."},
    {"name": "Chana Masala", "p": 15, "c": 60, "f": 8, "fiber": 12, "kcal": 400, "cat": "Dinner", "veg": True, "cuisine": "Indian",
     "prep": "Soak and boil chickpeas; cook with onion-tomato gravy & spices; simmer and serve with rice or bread."},
    {"name": "Grilled Chicken Breast", "p": 31, "c": 0, "f": 3.6, "fiber": 0, "kcal": 165, "cat": "Protein", "veg": False, "cuisine": "Western",
     "prep": "Season and grill 6-8 min per side until cooked through."},
    {"name": "Brown Rice (1 cup)", "p": 5, "c": 45, "f": 1.8, "fiber": 3.5, "kcal": 216, "cat": "Grains", "veg": True, "cuisine": "Western",
     "prep": "Rinse rice; cook 1:2 rice:water, simmer ~35 minutes until tender."},
    {"name": "Grilled Fish with Veggies", "p": 40, "c": 20, "f": 18, "fiber": 4, "kcal": 500, "cat": "Dinner", "veg": False, "cuisine": "Mediterranean",
     "prep": "Season fish; grill 8-12 minutes; roast veggies with olive oil and serve."},
    {"name": "Greek Salad with Feta", "p": 10, "c": 25, "f": 15, "fiber": 5, "kcal": 300, "cat": "Salad", "veg": True, "cuisine": "Mediterranean",
     "prep": "Chop cucumber, tomato, onion; add feta, olives, olive oil & herbs; toss and serve."},
    {"name": "Oats with Milk & Berries", "p": 12, "c": 60, "f": 8, "fiber": 7, "kcal": 350, "cat": "Breakfast", "veg": True, "cuisine": "Global",
     "prep": "Cook oats in milk; top with fresh berries and a drizzle of honey."},
    {"name": "Eggs (2 large)", "p": 12, "c": 1, "f": 10, "fiber": 0, "kcal": 155, "cat": "Breakfast", "veg": True, "cuisine": "Global",
     "prep": "Boil, scramble, or omelette—cook to preference."},
    {"name": "Lentils (1 cup cooked)", "p": 18, "c": 40, "f": 0.8, "fiber": 15.6, "kcal": 230, "cat": "Legumes", "veg": True, "cuisine": "Global",
     "prep": "Rinse lentils and simmer ~20 min until tender; season to taste."},
    {"name": "Pasta Bolognese", "p": 30, "c": 90, "f": 22, "fiber": 4, "kcal": 700, "cat": "Dinner", "veg": False, "cuisine": "Western",
     "prep": "Cook pasta; simmer minced meat with tomato sauce and seasonings; combine and serve."},
    {"name": "Hummus with Pita", "p": 12, "c": 45, "f": 12, "fiber": 8, "kcal": 380, "cat": "Snack", "veg": True, "cuisine": "Mediterranean",
     "prep": "Blend chickpeas, tahini, lemon & garlic; serve with warmed pita."},
    {"name": "Mixed Veg Salad", "p": 4, "c": 12, "f": 6, "fiber": 5, "kcal": 120, "cat": "Salad", "veg": True, "cuisine": "Global",
     "prep": "Chop mixed veggies; toss with olive oil and lemon."},
]

RECIPES_DF = pd.DataFrame(RECIPES)
# -------- Expanded Global Recipe Database --------
RECIPES = [
    # --- North America ---
    {"name": "Grilled Chicken Breast", "p": 31, "c": 0, "f": 3.6, "fiber": 0, "kcal": 165, "cat": "Meat", "veg": False, "region": "North America"},
    {"name": "Oatmeal with Berries", "p": 6, "c": 27, "f": 3, "fiber": 4, "kcal": 150, "cat": "Breakfast", "veg": True, "region": "North America"},
    {"name": "Turkey Sandwich", "p": 20, "c": 30, "f": 5, "fiber": 3, "kcal": 300, "cat": "Lunch", "veg": False, "region": "North America"},
    {"name": "Caesar Salad", "p": 8, "c": 10, "f": 7, "fiber": 2, "kcal": 180, "cat": "Salad", "veg": True, "region": "North America"},

    # --- Europe ---
    {"name": "Greek Salad", "p": 5, "c": 7, "f": 8, "fiber": 2, "kcal": 120, "cat": "Salad", "veg": True, "region": "Europe"},
    {"name": "Spaghetti with Tomato Sauce", "p": 12, "c": 42, "f": 4, "fiber": 3, "kcal": 240, "cat": "Pasta", "veg": True, "region": "Europe"},
    {"name": "Ratatouille", "p": 3, "c": 12, "f": 5, "fiber": 4, "kcal": 110, "cat": "Vegetables", "veg": True, "region": "Europe"},
    {"name": "Grilled Trout", "p": 20, "c": 0, "f": 10, "fiber": 0, "kcal": 220, "cat": "Fish", "veg": False, "region": "Europe"},

    # --- Asia ---
    {"name": "Chicken Teriyaki", "p": 25, "c": 15, "f": 7, "fiber": 1, "kcal": 230, "cat": "Asian Dish", "veg": False, "region": "Asia"},
    {"name": "Vegetable Fried Rice", "p": 6, "c": 45, "f": 8, "fiber": 3, "kcal": 280, "cat": "Asian Dish", "veg": True, "region": "Asia"},
    {"name": "Tofu Stir Fry", "p": 12, "c": 18, "f": 10, "fiber": 4, "kcal": 220, "cat": "Asian Dish", "veg": True, "region": "Asia"},
    {"name": "Sushi Roll (Salmon)", "p": 15, "c": 32, "f": 5, "fiber": 2, "kcal": 210, "cat": "Snack", "veg": False, "region": "Asia"},

    # --- South America ---
    {"name": "Quinoa Bowl", "p": 8, "c": 39, "f": 5, "fiber": 5, "kcal": 220, "cat": "Grains", "veg": True, "region": "South America"},
    {"name": "Grilled Fish with Lime", "p": 22, "c": 2, "f": 9, "fiber": 0, "kcal": 200, "cat": "Fish", "veg": False, "region": "South America"},
    {"name": "Black Bean Soup", "p": 10, "c": 28, "f": 4, "fiber": 7, "kcal": 190, "cat": "Soup", "veg": True, "region": "South America"},
    {"name": "Arepas with Cheese", "p": 12, "c": 30, "f": 10, "fiber": 3, "kcal": 240, "cat": "Snack", "veg": True, "region": "South America"},

    # --- Africa ---
    {"name": "Chickpea Stew", "p": 10, "c": 30, "f": 6, "fiber": 7, "kcal": 240, "cat": "Legumes", "veg": True, "region": "Africa"},
    {"name": "Grilled Plantain", "p": 2, "c": 30, "f": 0.3, "fiber": 2, "kcal": 120, "cat": "Fruit", "veg": True, "region": "Africa"},
    {"name": "Lentil Soup", "p": 12, "c": 25, "f": 4, "fiber": 8, "kcal": 200, "cat": "Soup", "veg": True, "region": "Africa"},
    {"name": "Jollof Rice with Chicken", "p": 20, "c": 45, "f": 10, "fiber": 4, "kcal": 350, "cat": "Main", "veg": False, "region": "Africa"},

    # --- Middle East ---
    {"name": "Hummus with Pita", "p": 7, "c": 25, "f": 9, "fiber": 4, "kcal": 220, "cat": "Snack", "veg": True, "region": "Middle East"},
    {"name": "Chicken Shawarma", "p": 28, "c": 5, "f": 12, "fiber": 1, "kcal": 250, "cat": "Meat", "veg": False, "region": "Middle East"},
    {"name": "Falafel with Salad", "p": 10, "c": 20, "f": 8, "fiber": 5, "kcal": 180, "cat": "Snack", "veg": True, "region": "Middle East"},
    {"name": "Tabbouleh", "p": 4, "c": 12, "f": 6, "fiber": 3, "kcal": 120, "cat": "Salad", "veg": True, "region": "Middle East"},

    # --- Oceania ---
    {"name": "Grilled Salmon with Veggies", "p": 23, "c": 5, "f": 10, "fiber": 2, "kcal": 240, "cat": "Fish", "veg": False, "region": "Oceania"},
    {"name": "Avocado Toast", "p": 6, "c": 20, "f": 9, "fiber": 3, "kcal": 210, "cat": "Breakfast", "veg": True, "region": "Oceania"},
    {"name": "Meat Pie", "p": 18, "c": 25, "f": 12, "fiber": 1, "kcal": 320, "cat": "Snack", "veg": False, "region": "Oceania"},
    {"name": "Veggie Burger", "p": 12, "c": 28, "f": 10, "fiber": 4, "kcal": 250, "cat": "Lunch", "veg": True, "region": "Oceania"},
]
# -------- Expanded Global Recipe Database --------
RECIPES = [
    # --- North America ---
    {"name": "Grilled Chicken Breast", "p": 31, "c": 0, "f": 3.6, "fiber": 0, "kcal": 165, "cat": "Meat", "veg": False, "region": "North America"},
    {"name": "Oatmeal with Berries", "p": 6, "c": 27, "f": 3, "fiber": 4, "kcal": 150, "cat": "Breakfast", "veg": True, "region": "North America"},
    {"name": "Turkey Sandwich", "p": 20, "c": 30, "f": 5, "fiber": 3, "kcal": 300, "cat": "Lunch", "veg": False, "region": "North America"},
    {"name": "Caesar Salad", "p": 8, "c": 10, "f": 7, "fiber": 2, "kcal": 180, "cat": "Salad", "veg": True, "region": "North America"},

    # --- Europe ---
    {"name": "Greek Salad", "p": 5, "c": 7, "f": 8, "fiber": 2, "kcal": 120, "cat": "Salad", "veg": True, "region": "Europe"},
    {"name": "Spaghetti with Tomato Sauce", "p": 12, "c": 42, "f": 4, "fiber": 3, "kcal": 240, "cat": "Pasta", "veg": True, "region": "Europe"},
    {"name": "Ratatouille", "p": 3, "c": 12, "f": 5, "fiber": 4, "kcal": 110, "cat": "Vegetables", "veg": True, "region": "Europe"},
    {"name": "Grilled Trout", "p": 20, "c": 0, "f": 10, "fiber": 0, "kcal": 220, "cat": "Fish", "veg": False, "region": "Europe"},

    # --- Asia ---
    {"name": "Chicken Teriyaki", "p": 25, "c": 15, "f": 7, "fiber": 1, "kcal": 230, "cat": "Asian Dish", "veg": False, "region": "Asia"},
    {"name": "Vegetable Fried Rice", "p": 6, "c": 45, "f": 8, "fiber": 3, "kcal": 280, "cat": "Asian Dish", "veg": True, "region": "Asia"},
    {"name": "Tofu Stir Fry", "p": 12, "c": 18, "f": 10, "fiber": 4, "kcal": 220, "cat": "Asian Dish", "veg": True, "region": "Asia"},
    {"name": "Sushi Roll (Salmon)", "p": 15, "c": 32, "f": 5, "fiber": 2, "kcal": 210, "cat": "Snack", "veg": False, "region": "Asia"},

    # --- South America ---
    {"name": "Quinoa Bowl", "p": 8, "c": 39, "f": 5, "fiber": 5, "kcal": 220, "cat": "Grains", "veg": True, "region": "South America"},
    {"name": "Grilled Fish with Lime", "p": 22, "c": 2, "f": 9, "fiber": 0, "kcal": 200, "cat": "Fish", "veg": False, "region": "South America"},
    {"name": "Black Bean Soup", "p": 10, "c": 28, "f": 4, "fiber": 7, "kcal": 190, "cat": "Soup", "veg": True, "region": "South America"},
    {"name": "Arepas with Cheese", "p": 12, "c": 30, "f": 10, "fiber": 3, "kcal": 240, "cat": "Snack", "veg": True, "region": "South America"},

    # --- Africa ---
    {"name": "Chickpea Stew", "p": 10, "c": 30, "f": 6, "fiber": 7, "kcal": 240, "cat": "Legumes", "veg": True, "region": "Africa"},
    {"name": "Grilled Plantain", "p": 2, "c": 30, "f": 0.3, "fiber": 2, "kcal": 120, "cat": "Fruit", "veg": True, "region": "Africa"},
    {"name": "Lentil Soup", "p": 12, "c": 25, "f": 4, "fiber": 8, "kcal": 200, "cat": "Soup", "veg": True, "region": "Africa"},
    {"name": "Jollof Rice with Chicken", "p": 20, "c": 45, "f": 10, "fiber": 4, "kcal": 350, "cat": "Main", "veg": False, "region": "Africa"},

    # --- Middle East ---
    {"name": "Hummus with Pita", "p": 7, "c": 25, "f": 9, "fiber": 4, "kcal": 220, "cat": "Snack", "veg": True, "region": "Middle East"},
    {"name": "Chicken Shawarma", "p": 28, "c": 5, "f": 12, "fiber": 1, "kcal": 250, "cat": "Meat", "veg": False, "region": "Middle East"},
    {"name": "Falafel with Salad", "p": 10, "c": 20, "f": 8, "fiber": 5, "kcal": 180, "cat": "Snack", "veg": True, "region": "Middle East"},
    {"name": "Tabbouleh", "p": 4, "c": 12, "f": 6, "fiber": 3, "kcal": 120, "cat": "Salad", "veg": True, "region": "Middle East"},

    # --- Oceania ---
    {"name": "Grilled Salmon with Veggies", "p": 23, "c": 5, "f": 10, "fiber": 2, "kcal": 240, "cat": "Fish", "veg": False, "region": "Oceania"},
    {"name": "Avocado Toast", "p": 6, "c": 20, "f": 9, "fiber": 3, "kcal": 210, "cat": "Breakfast", "veg": True, "region": "Oceania"},
    {"name": "Meat Pie", "p": 18, "c": 25, "f": 12, "fiber": 1, "kcal": 320, "cat": "Snack", "veg": False, "region": "Oceania"},
    {"name": "Veggie Burger", "p": 12, "c": 28, "f": 10, "fiber": 4, "kcal": 250, "cat": "Lunch", "veg": True, "region": "Oceania"},
]

RECIPES_DF = pd.DataFrame(RECIPES)

# =========================
# -------- Utilities -------
# =========================

def sanitize_key(s: str) -> str:
    """Create a short widget-safe key from a string"""
    s2 = re.sub(r"\s+", "_", str(s)).strip()
    s2 = re.sub(r"[^\w\-_.]", "", s2)  # keep only word chars, dash, underscore, dot
    return s2[:60]  # limit length

def mifflin_st_jeor(sex: str, age: int, height_cm: float, weight_kg: float) -> float:
    return 10 * weight_kg + 6.25 * height_cm - 5 * age + (5 if sex == "Male" else -161)

def goal_adjustment(goal: str, rate_kg_per_week: float) -> float:
    if goal == "Maintain":
        return 0.0
    daily_change = (rate_kg_per_week * 7700.0) / 7.0
    return -daily_change if goal == "Lose fat" else daily_change

def macro_targets(calories: float, preset_name: str, custom_ratios=None) -> Dict[str, float]:
    if preset_name == "Custom" and custom_ratios:
        p_ratio, c_ratio, f_ratio = custom_ratios
    else:
        p_ratio, c_ratio, f_ratio = MACRO_PRESETS.get(preset_name, (0.30, 0.40, 0.30))
    return {
        "protein_g": (calories * p_ratio) / 4.0,
        "carbs_g": (calories * c_ratio) / 4.0,
        "fat_g": (calories * f_ratio) / 9.0,
    }

def protein_floor(weight_kg: float, g_per_kg: float) -> float:
    return weight_kg * g_per_kg

def pick_meals_for_day(meals_per_day: int, veg_only: bool, cuisine: str) -> List[Dict]:
    """Pick meals respecting veg_only and cuisine preference (fallback to global)."""
    picks = []
    df = RECIPES_DF.copy()
    if veg_only:
        df = df[df["veg"] == True]
    # build cuisine-specific pool
    if cuisine != "Global":
        df_cuisine = df[df["cuisine"] == cuisine]
    else:
        df_cuisine = pd.DataFrame()  # empty
    for _ in range(meals_per_day):
        if not df_cuisine.empty:
            choice = df_cuisine.sample(1).iloc[0].to_dict()
        else:
            choice = df.sample(1).iloc[0].to_dict()
        picks.append(choice)
    return picks

def day_summary(meals: List[Dict]) -> Dict[str, float]:
    s = {"kcal": 0.0, "protein_g": 0.0, "carbs_g": 0.0, "fat_g": 0.0, "fiber_g": 0.0}
    for m in meals:
        s["kcal"] += float(m.get("kcal", 0.0))
        s["protein_g"] += float(m.get("p", m.get("protein", 0.0)))
        s["carbs_g"] += float(m.get("c", m.get("carbs", 0.0)))
        s["fat_g"] += float(m.get("f", m.get("fat", 0.0)))
        s["fiber_g"] += float(m.get("fiber", 0.0))
    return s

def smart_swap_candidate(current_meal: Dict, veg_only: bool, cuisine: str) -> Dict:
    """
    Try to find a replacement:
    1) same category & same cuisine
    2) same category (any cuisine)
    3) any recipe (as last resort)
    Avoid returning the same recipe.
    Use a simple scoring on macros to prefer closer matches.
    """
    df = RECIPES_DF.copy()
    if veg_only:
        df = df[df["veg"] == True]

    # prefer same category & cuisine
    candidates = df[(df["cat"] == current_meal["cat"]) & (df["cuisine"] == cuisine)]
    if candidates.empty:
        candidates = df[df["cat"] == current_meal["cat"]]
    if candidates.empty:
        candidates = df

    # exclude identical name
    candidates = candidates[candidates["name"] != current_meal["name"]]
    if candidates.empty:
        return current_meal

    # compute simple score (distance on macronutrients)
    def score_row(row):
        dp = abs(row.get("p", row.get("protein", 0)) - current_meal.get("p", current_meal.get("protein", 0)))
        dc = abs(row.get("c", row.get("carbs", 0)) - current_meal.get("c", current_meal.get("carbs", 0)))
        dfat = abs(row.get("f", row.get("fat", 0)) - current_meal.get("f", current_meal.get("fat", 0)))
        return 0.5 * dp + 0.3 * dc + 0.2 * dfat

    scored = candidates.copy()
    scored["_score"] = scored.apply(score_row, axis=1)
    best = scored.sort_values("_score").iloc[0].to_dict()
    # convert pandas types to python builtins (float->float) done by to_dict
    return best

# =========================
# -------- UI Setup -------
# =========================

st.set_page_config(page_title=APP_TITLE, page_icon="💪", layout="wide")
st.title(APP_TITLE)
st.info(random.choice(QUOTES))

# Session initial state
if "plan" not in st.session_state:
    st.session_state.plan = {}  # day index (1..7) -> list of meals
if "summaries" not in st.session_state:
    st.session_state.summaries = {}
if "weekly_progress" not in st.session_state:
    st.session_state.weekly_progress = []
if "routine" not in st.session_state:
    st.session_state.routine = {d: "Rest" for d in ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]}

# -------- Sidebar Inputs --------
with st.sidebar:
    st.header("Your Profile")
    col1, col2 = st.columns(2)
    with col1:
        sex = st.selectbox("Sex", ["Female", "Male"], key="sex")
        age = st.number_input("Age", min_value=12, max_value=100, value=20, step=1, key="age")
        height_cm = st.number_input("Height (cm)", min_value=120, max_value=220, value=165, step=1, key="height")
    with col2:
        weight_kg = st.number_input("Weight (kg)", min_value=30.0, max_value=200.0, value=55.0, step=0.5, key="weight")
        activity = st.selectbox("Activity Level", list(ACTIVITY_FACTORS.keys()), index=1, key="activity")

    st.header("Preferences")
    nationality = st.selectbox("Preferred Cuisine", NATIONALITIES, index=0, key="nationality")
    st.checkbox("Vegetarian only", value=False, key="veg_only")

    st.header("Goal")
    goal = st.selectbox("Primary Goal", GOALS, index=0, key="goal")
    rate = 0.0 if goal == "Maintain" else st.slider("Weekly change (kg/week)", 0.1, 1.0, 0.5, 0.1, key="rate")

    st.header("Macros")
    preset = st.selectbox("Macro Preset", list(MACRO_PRESETS.keys()) + ["Custom"], index=0, key="preset")
    if preset == "Custom":
        p_pct = st.slider("Protein %", 10, 50, 30, 1, key="p_pct")
        c_pct = st.slider("Carb %", 10, 60, 40, 1, key="c_pct")
        f_pct = int(100 - p_pct - c_pct)
        f_pct = max(0, f_pct)
        st.write(f"Fat % auto: **{f_pct}%**")
        custom = (p_pct / 100, c_pct / 100, f_pct / 100)
    else:
        custom = None

# -------- Calculations --------
bmr = mifflin_st_jeor(sex, int(age), float(height_cm), float(weight_kg))
tee = bmr * ACTIVITY_FACTORS[activity]
daily_delta = goal_adjustment(goal, float(rate))
cal_target = int(round(tee + daily_delta))
cal_target = max(1200 if sex == "Female" else 1400, cal_target)

macros = macro_targets(cal_target, preset if custom is None else "Custom", custom)
# enforce protein floor
protein_min_override = True
if protein_min_override:
    min_protein = protein_floor(float(weight_kg), 1.6)
    if macros["protein_g"] < min_protein:
        macros["protein_g"] = float(min_protein)
        cal_used = macros["protein_g"] * 4.0 + macros["fat_g"] * 9.0
        cal_left = float(cal_target) - cal_used
        macros["carbs_g"] = max(0.0, cal_left / 4.0)

# =========================
# -------- Main Tabs -------
# =========================
info_tab, plan_tab, progress_tab, routine_tab = st.tabs([
    "📌 Overview", "🥗 Meal Plan", "📊 Progress", "🗓️ Routine Planner"
])

with info_tab:
    left, right = st.columns([1, 1])
    with left:
        st.subheader("Daily Targets")
        st.metric("Calories (kcal)", f"{cal_target}")
        targets_df = pd.DataFrame({
            "Target (g)": [round(macros["protein_g"]), round(macros["carbs_g"]), round(macros["fat_g"])]
        }, index=["Protein", "Carbs", "Fat"]).T
        st.dataframe(targets_df, use_container_width=True)
    with right:
        st.subheader("Energy & Body Stats")
        stats_df = pd.DataFrame({
            "BMR": [round(bmr)],
            "TDEE": [round(tee)],
            "BMI": [round(float(weight_kg) / ((float(height_cm) / 100.0) ** 2), 1)],
            "Activity": [activity],
            "Preferred Cuisine": [nationality]
        })
        st.dataframe(stats_df, use_container_width=True)

with plan_tab:
    st.subheader("7-Day Balanced Meal Plan (Nationality-aware)")

    meals_per_day = st.selectbox("Meals per day", [1, 2, 3, 4], index=2, key="meals_per_day")

    # Generate plan if none or regenerate request
    if st.button("🔄 Regenerate 7-Day Plan", key="regen"):
        st.session_state.plan = {}
        st.session_state.summaries = {}
        for day in range(1, 8):
            meals = pick_meals_for_day(int(meals_per_day), bool(st.session_state.get("veg_only", False)), nationality)
            st.session_state.plan[day] = meals
            st.session_state.summaries[day] = day_summary(meals)
        st.success("New 7-day plan generated!")
        try:
            st.rerun()
        except AttributeError:
            st.experimental_rerun()

    # If no plan yet, build a default once
    if not st.session_state.plan:
        for day in range(1, 8):
            meals = pick_meals_for_day(int(meals_per_day), bool(st.session_state.get("veg_only", False)), nationality)
            st.session_state.plan[day] = meals
            st.session_state.summaries[day] = day_summary(meals)

    plan_records = []
    # Display each day
    for day in range(1, 8):
        meals = st.session_state.plan.get(day, [])
        summary = day_summary(meals)
        st.session_state.summaries[day] = summary
        deficit = int(round(summary["kcal"] - cal_target))

        with st.expander(f"Day {day} — {int(summary['kcal'])} kcal (Δ {deficit:+} kcal)"):
            # show table-like summary
            if meals:
                df_display = pd.DataFrame(meals)[["name", "kcal", "p", "c", "f", "fiber", "cat", "cuisine"]].copy()
                df_display.columns = ["Item", "kcal", "Protein (g)", "Carbs (g)", "Fat (g)", "Fiber (g)", "Type", "Cuisine"]
                st.dataframe(df_display, use_container_width=True)
            else:
                st.write("No meals for this day.")

            # Macro progress bars
            mcols = st.columns(4)
            for i, (lab, val, tgt) in enumerate([
                ("Calories", summary["kcal"], cal_target),
                ("Protein (g)", summary["protein_g"], macros["protein_g"]),
                ("Carbs (g)", summary["carbs_g"], macros["carbs_g"]),
                ("Fat (g)", summary["fat_g"], macros["fat_g"]),
            ]):
                with mcols[i]:
                    pct = min(1.0, float(val) / float(tgt)) if tgt > 0 else 0.0
                    st.write(f"**{lab}**: {int(val)}/{int(tgt)}")
                    st.progress(pct)

            # Warnings
            warn = []
            if summary["protein_g"] < max(0.85 * macros["protein_g"], protein_floor(float(weight_kg), 1.2)):
                warn.append("Protein appears low — consider a high-protein swap.")
            if summary["fiber_g"] < 25:
                warn.append("Fiber < 25g — add veggies/fruit/legumes.")
            if warn:
                st.warning("\n".join(warn))

            # Per-meal controls (enumerate to give unique idx)
            for idx, meal in enumerate(meals):
                sanitized_name = sanitize_key(meal["name"])
                swap_key = f"swap_day{day}_idx{idx}_{sanitized_name}"
                remove_key = f"remove_day{day}_idx{idx}_{sanitized_name}"
                smart_key = f"smartswap_day{day}_idx{idx}_{sanitized_name}"

                c1, c2, c3 = st.columns([0.55, 0.25, 0.20])
                with c1:
                    st.write(f"**{meal['name']}** — {meal['kcal']} kcal | P{meal.get('p', meal.get('protein',0))} C{meal.get('c', meal.get('carbs',0))} F{meal.get('f', meal.get('fat',0))} | {meal.get('cat')}, {meal.get('cuisine')}")
                    with st.expander("👩‍🍳 Preparation"):
                        st.write(meal.get("prep", "No preparation steps available."))
                with c2:
                    if st.button("🔁 Smart Swap (nationality-aware)", key=smart_key):
                        replacement = smart_swap_candidate(meal, bool(st.session_state.get("veg_only", False)), nationality)
                        # apply swap at same index
                        st.session_state.plan[day][idx] = replacement
                        st.session_state.summaries[day] = day_summary(st.session_state.plan[day])
                        try:
                            st.rerun()
                        except AttributeError:
                            st.experimental_rerun()
                with c3:
                    if st.button("❌ Remove", key=remove_key):
                        # safe removal: replace with empty selection
                        st.session_state.plan[day].pop(idx)
                        st.session_state.summaries[day] = day_summary(st.session_state.plan[day])
                        try:
                            st.rerun()
                        except AttributeError:
                            st.experimental_rerun()

            # collect CSV records
            for rec in st.session_state.plan[day]:
                plan_records.append({
                    "Week": 1,
                    "Day": day,
                    "Item": rec["name"],
                    "Type": rec.get("cat"),
                    "kcal": rec.get("kcal"),
                    "Protein (g)": rec.get("p", rec.get("protein", 0)),
                    "Carbs (g)": rec.get("c", rec.get("carbs", 0)),
                    "Fat (g)": rec.get("f", rec.get("fat", 0)),
                    "Fiber (g)": rec.get("fiber", 0),
                    "Veg": rec.get("veg", False),
                    "Cuisine": rec.get("cuisine", "Global")
                })

    # Export meal plan CSV
    if plan_records:
        full_plan_df = pd.DataFrame(plan_records)
        csv = full_plan_df.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Download Meal Plan CSV", data=csv, file_name="meal_plan.csv", mime="text/csv", key="dl_meals")

with progress_tab:
    st.subheader("Weekly Progress Tracker & Charts")
    goal_check = st.radio("Did you reach your weekly goal?", ["Yes", "No", "Partially"], index=2, key="goal_check")
    if st.button("Submit Week Progress", key="submit_progress"):
        st.session_state.weekly_progress.append({
            "Week": len(st.session_state.weekly_progress) + 1,
            "Goal": goal,
            "Rate (kg/week)": float(rate) if goal != "Maintain" else 0.0,
            "Achieved": goal_check,
            "Calories Target": cal_target,
        })
        st.success("Weekly progress logged.")
    if st.session_state.weekly_progress:
        st.dataframe(pd.DataFrame(st.session_state.weekly_progress), use_container_width=True)

    # Charts built from summaries
    if st.session_state.summaries:
        days = sorted(st.session_state.summaries.keys())
        cal_series = [st.session_state.summaries[d]["kcal"] for d in days]
        prot_series = [st.session_state.summaries[d]["protein_g"] for d in days]
        carb_series = [st.session_state.summaries[d]["carbs_g"] for d in days]
        fat_series = [st.session_state.summaries[d]["fat_g"] for d in days]

        chart_df = pd.DataFrame({
            "Day": [f"D{d}" for d in days],
            "Calories": cal_series,
            "Protein (g)": prot_series,
            "Carbs (g)": carb_series,
            "Fat (g)": fat_series,
        }).set_index("Day")

        st.write("**Calories vs Target**")
        st.line_chart(chart_df[["Calories"]])
        st.caption(f"Target: {cal_target} kcal")

        st.write("**Macros (g)**")
        st.line_chart(chart_df[["Protein (g)", "Carbs (g)", "Fat (g)"]])
        st.caption(f"Targets — Protein: {int(macros['protein_g'])}g, Carbs: {int(macros['carbs_g'])}g, Fat: {int(macros['fat_g'])}g")

with routine_tab:
    st.subheader("Weekly Workout Routine Planner")
    st.caption("Tip: Pair Pilates in the morning and cardio in the evening if that matches your routine ✨")

    rcols = st.columns(7)
    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    for i, d in enumerate(days):
        with rcols[i]:
            st.write(f"**{d}**")
            st.session_state.routine[d] = st.selectbox(
                " ", WORKOUT_OPTIONS, index=0,
                key=f"routine_{d}", label_visibility="collapsed"
            )

    routine_df = pd.DataFrame({
        "Day": days,
        "Workout": [st.session_state.routine[d] for d in days]
    })
    st.dataframe(routine_df, use_container_width=True)

    r_csv = routine_df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download Routine CSV", data=r_csv, file_name="routine_plan.csv", mime="text/csv", key="dl_routine")

# =========================
# End of app
# =========================
