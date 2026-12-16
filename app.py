import re
import streamlit as st

# ==========================================
# GENERATIVE RECIPE CREATOR
# ==========================================

st.set_page_config(
    page_title="Generative Recipe Creator",
    page_icon="🍳",
    layout="wide"
)

st.title("🍳 Generative Recipe Creator")
st.write(
    "Enter the ingredients available at home and discover "
    "Indian household recipes based on your ingredients."
)

# ==========================================
# PANTRY STAPLES
# ==========================================

PANTRY_STAPLES = {
    "salt", "oil", "cooking oil", "water", "turmeric",
    "turmeric powder", "red chilli powder", "chilli powder",
    "cumin", "cumin seeds", "mustard seeds", "mustard",
    "garam masala", "coriander powder", "coriander leaves",
    "curry leaves", "hing", "asafoetida", "pepper",
    "black pepper", "ghee"
}

# ==========================================
# RECIPE DATABASE
# ==========================================

RECIPES = [
    {
        "name": "Egg Fried Rice",
        "category": "Rice", "meal": "Lunch / Dinner",
        "diet": "Non-Vegetarian", "difficulty": "Easy",
        "required": ["rice", "egg", "onion"],
        "optional": ["green chilli", "carrot", "beans", "spring onion"],
        "time": "15 minutes",
        "instructions": [
            "Cook the rice and let it cool slightly.",
            "Heat oil in a pan. Add chopped onion and green chilli.",
            "Add beaten egg and scramble until cooked.",
            "Add rice, salt and pepper. Mix well and stir-fry.",
            "Serve hot."
        ]
    },
    {
        "name": "Andhra Egg Rice",
        "category": "Rice", "meal": "Lunch / Dinner",
        "diet": "Non-Vegetarian", "difficulty": "Easy",
        "required": ["rice", "egg", "onion"],
        "optional": ["green chilli", "curry leaves", "tomato"],
        "time": "15 minutes",
        "instructions": [
            "Heat oil and add mustard seeds and curry leaves.",
            "Add onion and green chilli; saute until soft.",
            "Add beaten egg and cook while stirring.",
            "Add cooked rice, salt and chilli powder. Mix thoroughly.",
            "Serve warm."
        ]
    },
    {
        "name": "Egg Bhurji",
        "category": "Egg", "meal": "Breakfast / Side dish",
        "diet": "Non-Vegetarian", "difficulty": "Easy",
        "required": ["egg", "onion"],
        "optional": ["tomato", "green chilli", "coriander leaves"],
        "time": "10 minutes",
        "instructions": [
            "Heat oil and saute chopped onion and green chilli.",
            "Add tomato if available and cook until soft.",
            "Break in the eggs, add salt and chilli powder.",
            "Stir until the eggs are fully cooked.",
            "Garnish with coriander leaves."
        ]
    },
    {
        "name": "Onion Rice",
        "category": "Rice", "meal": "Lunch / Dinner",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["rice", "onion"],
        "optional": ["green chilli", "curry leaves", "peanuts"],
        "time": "12 minutes",
        "instructions": [
            "Heat oil and add mustard seeds and curry leaves.",
            "Add sliced onion and green chilli; saute until golden.",
            "Add cooked rice, salt and turmeric.",
            "Mix gently and cook for two minutes.",
            "Serve with curd or pickle if available."
        ]
    },
    {
        "name": "Tomato Rice",
        "category": "Rice", "meal": "Lunch / Dinner",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["rice", "tomato", "onion"],
        "optional": ["green chilli", "curry leaves", "ginger", "garlic"],
        "time": "20 minutes",
        "instructions": [
            "Heat oil and add mustard seeds, curry leaves and green chilli.",
            "Add onion and saute until soft.",
            "Add chopped tomato, turmeric, chilli powder and salt.",
            "Cook until the tomato becomes soft.",
            "Mix in cooked rice and serve."
        ]
    },
    {
        "name": "Curd Rice",
        "category": "Rice", "meal": "Lunch",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["rice", "curd"],
        "optional": ["milk", "ginger", "green chilli", "curry leaves", "pomegranate"],
        "time": "10 minutes",
        "instructions": [
            "Mash the cooked rice lightly and allow it to cool.",
            "Mix with curd and a little milk if needed.",
            "Heat oil and add mustard seeds, curry leaves and ginger.",
            "Add the tempering to the rice and mix.",
            "Serve fresh."
        ]
    },
    {
        "name": "Lemon Rice",
        "category": "Rice", "meal": "Breakfast / Lunch",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["rice", "lemon"],
        "optional": ["peanuts", "green chilli", "curry leaves", "turmeric"],
        "time": "10 minutes",
        "instructions": [
            "Heat oil and add mustard seeds, peanuts, green chilli and curry leaves.",
            "Add turmeric and switch off the heat.",
            "Add cooked rice and salt; mix gently.",
            "Add lemon juice and mix again.",
            "Serve with pickle or papad if available."
        ]
    },
    {
        "name": "Potato Fry",
        "category": "Vegetable", "meal": "Lunch / Dinner side dish",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["potato"],
        "optional": ["onion", "garlic", "curry leaves"],
        "time": "20 minutes",
        "instructions": [
            "Peel and cut potatoes into small cubes.",
            "Heat oil and add mustard seeds and curry leaves.",
            "Add potatoes, salt, turmeric and chilli powder.",
            "Cover and cook on low heat until tender.",
            "Cook uncovered briefly for a crisp finish."
        ]
    },
    {
        "name": "Aloo Tomato Curry",
        "category": "Curry", "meal": "Lunch / Dinner",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["potato", "tomato", "onion"],
        "optional": ["green chilli", "ginger", "garlic"],
        "time": "25 minutes",
        "instructions": [
            "Heat oil and saute onion with green chilli.",
            "Add tomato, turmeric, chilli powder and salt.",
            "Cook until the tomato softens.",
            "Add chopped potato and water. Cover and cook until tender.",
            "Garnish with coriander leaves if available."
        ]
    },
    {
        "name": "Tomato Onion Chutney",
        "category": "Chutney", "meal": "Breakfast / Side dish",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["tomato", "onion"],
        "optional": ["red chilli", "garlic", "tamarind"],
        "time": "15 minutes",
        "instructions": [
            "Heat a little oil and saute onion and red chilli.",
            "Add chopped tomato and cook until soft.",
            "Cool the mixture and grind it to a paste.",
            "Add salt and adjust consistency with water.",
            "Serve with idli, dosa or rice."
        ]
    },
    {
        "name": "Besan Chilla",
        "category": "Breakfast", "meal": "Breakfast / Snack",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["besan", "onion"],
        "optional": ["tomato", "green chilli", "coriander leaves"],
        "time": "15 minutes",
        "instructions": [
            "Mix besan, chopped onion, salt, chilli powder and water into a batter.",
            "Add tomato and coriander leaves if available.",
            "Spread batter on a lightly oiled hot pan.",
            "Cook both sides until golden and cooked through.",
            "Serve hot with chutney."
        ]
    },
    {
        "name": "Onion Dosa",
        "category": "Breakfast", "meal": "Breakfast / Dinner",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["dosa batter", "onion"],
        "optional": ["green chilli", "coriander leaves"],
        "time": "10 minutes",
        "instructions": [
            "Heat a dosa pan and spread dosa batter in a thin circle.",
            "Sprinkle chopped onion and green chilli on top.",
            "Drizzle oil around the edges.",
            "Cook until crisp and the base turns golden.",
            "Fold and serve with chutney or sambar."
        ]
    },
    {
        "name": "Vegetable Upma",
        "category": "Breakfast", "meal": "Breakfast",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["rava", "onion"],
        "optional": ["carrot", "peas", "green chilli", "ginger"],
        "time": "20 minutes",
        "instructions": [
            "Dry-roast rava lightly and keep aside.",
            "Heat oil; add mustard seeds, curry leaves and green chilli.",
            "Add onion and available vegetables; saute.",
            "Add water and salt. Bring to a boil.",
            "Add rava slowly while stirring. Cook until soft."
        ]
    },
    {
        "name": "Poha",
        "category": "Breakfast", "meal": "Breakfast / Snack",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["poha", "onion"],
        "optional": ["potato", "peanuts", "green chilli", "lemon"],
        "time": "15 minutes",
        "instructions": [
            "Rinse poha quickly and let it soften.",
            "Heat oil and add mustard seeds, peanuts and green chilli.",
            "Add onion and potato if available; cook until tender.",
            "Add poha, turmeric and salt. Mix gently.",
            "Finish with lemon juice if available."
        ]
    },
    {
        "name": "Dal Tadka",
        "category": "Dal", "meal": "Lunch / Dinner",
        "diet": "Vegetarian", "difficulty": "Medium",
        "required": ["dal", "onion", "tomato"],
        "optional": ["garlic", "green chilli", "coriander leaves"],
        "time": "30 minutes",
        "instructions": [
            "Wash and pressure-cook dal with water and turmeric until soft.",
            "Heat oil or ghee; add cumin, onion and green chilli.",
            "Add tomato and cook until soft.",
            "Add cooked dal, salt and water as needed.",
            "Simmer and garnish with coriander."
        ]
    },
    {
        "name": "Tomato Pappu",
        "category": "Dal", "meal": "Lunch",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["dal", "tomato"],
        "optional": ["onion", "green chilli", "garlic", "tamarind"],
        "time": "25 minutes",
        "instructions": [
            "Wash dal and cook with chopped tomato, turmeric and water until soft.",
            "Mash the cooked dal gently.",
            "Heat oil and add mustard, cumin, garlic and curry leaves.",
            "Pour the tempering into the dal and add salt.",
            "Simmer briefly and serve with rice."
        ]
    },
    {
        "name": "Chicken Curry",
        "category": "Chicken", "meal": "Lunch / Dinner",
        "diet": "Non-Vegetarian", "difficulty": "Medium",
        "required": ["chicken", "onion", "tomato"],
        "optional": ["ginger", "garlic", "green chilli", "curd"],
        "time": "35 minutes",
        "instructions": [
            "Clean the chicken and keep it ready.",
            "Heat oil and saute onion until soft.",
            "Add ginger-garlic, tomato, turmeric, chilli powder and salt.",
            "Add chicken and cook until the masala coats the pieces.",
            "Add water, cover and cook until the chicken is thoroughly cooked."
        ]
    },
    {
        "name": "Pepper Chicken",
        "category": "Chicken", "meal": "Lunch / Dinner",
        "diet": "Non-Vegetarian", "difficulty": "Medium",
        "required": ["chicken", "onion"],
        "optional": ["black pepper", "ginger", "garlic", "curry leaves"],
        "time": "30 minutes",
        "instructions": [
            "Heat oil and saute onion, curry leaves and ginger-garlic if available.",
            "Add chicken, salt and turmeric.",
            "Cover and cook until the chicken releases moisture.",
            "Add crushed black pepper and cook until thoroughly done.",
            "Serve hot."
        ]
    },
    {
        "name": "Omelette",
        "category": "Egg", "meal": "Breakfast / Snack",
        "diet": "Non-Vegetarian", "difficulty": "Easy",
        "required": ["egg"],
        "optional": ["onion", "green chilli", "tomato"],
        "time": "5 minutes",
        "instructions": [
            "Beat the eggs with salt and pepper.",
            "Mix in chopped onion, chilli or tomato if available.",
            "Pour onto a lightly oiled hot pan.",
            "Cook both sides until fully set.",
            "Serve hot."
        ]
    },
    {
        "name": "Boiled Egg Masala",
        "category": "Egg", "meal": "Lunch / Dinner side dish",
        "diet": "Non-Vegetarian", "difficulty": "Easy",
        "required": ["egg", "onion", "tomato"],
        "optional": ["ginger", "garlic", "green chilli"],
        "time": "20 minutes",
        "instructions": [
            "Boil the eggs until firm, cool and peel them.",
            "Heat oil and saute onion with ginger-garlic if available.",
            "Add tomato, turmeric, chilli powder and salt.",
            "Add water and simmer until the masala thickens.",
            "Add boiled eggs and simmer for a few minutes."
        ]
    },
    {
        "name": "Cabbage Poriyal",
        "category": "Vegetable", "meal": "Lunch side dish",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["cabbage"],
        "optional": ["onion", "green chilli", "grated coconut"],
        "time": "15 minutes",
        "instructions": [
            "Heat oil and add mustard seeds, curry leaves and green chilli.",
            "Add onion if available and saute briefly.",
            "Add chopped cabbage, salt and a little water.",
            "Cover and cook until tender.",
            "Mix in grated coconut if available."
        ]
    },
    {
        "name": "Beans Poriyal",
        "category": "Vegetable", "meal": "Lunch side dish",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["beans"],
        "optional": ["onion", "grated coconut", "green chilli"],
        "time": "15 minutes",
        "instructions": [
            "Chop beans into small pieces.",
            "Heat oil and add mustard seeds, curry leaves and chilli.",
            "Add beans, salt and a splash of water.",
            "Cover and cook until tender.",
            "Add coconut if available and mix."
        ]
    },
    {
        "name": "Carrot Stir Fry",
        "category": "Vegetable", "meal": "Lunch side dish",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["carrot"],
        "optional": ["onion", "green chilli", "grated coconut"],
        "time": "12 minutes",
        "instructions": [
            "Chop or grate the carrot.",
            "Heat oil and add mustard seeds, curry leaves and green chilli.",
            "Add onion if available, then add carrot and salt.",
            "Cook until tender, adding a little water if needed.",
            "Finish with grated coconut if available."
        ]
    },
    {
        "name": "Chana Sundal",
        "category": "Snack", "meal": "Snack",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["chickpeas"],
        "optional": ["grated coconut", "green chilli", "lemon"],
        "time": "10 minutes (with cooked chickpeas)",
        "instructions": [
            "Use chickpeas already soaked and cooked until soft.",
            "Heat oil and add mustard seeds, curry leaves and green chilli.",
            "Add cooked chickpeas and salt; toss well.",
            "Cook for two to three minutes.",
            "Add coconut or lemon juice if available."
        ]
    },
    {
        "name": "Paneer Bhurji",
        "category": "Paneer", "meal": "Breakfast / Lunch / Dinner",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["paneer", "onion", "tomato"],
        "optional": ["green chilli", "capsicum", "ginger"],
        "time": "15 minutes",
        "instructions": [
            "Heat oil and saute onion and green chilli.",
            "Add tomato and cook until soft.",
            "Add turmeric, chilli powder and salt.",
            "Crumble paneer into the pan and mix gently.",
            "Cook for a few minutes and serve."
        ]
    },
    {
        "name": "Mushroom Pepper Fry",
        "category": "Vegetable", "meal": "Lunch / Dinner side dish",
        "diet": "Vegetarian", "difficulty": "Easy",
        "required": ["mushroom", "onion"],
        "optional": ["black pepper", "garlic", "curry leaves"],
        "time": "15 minutes",
        "instructions": [
            "Clean and slice the mushrooms.",
            "Heat oil and saute onion, garlic and curry leaves if available.",
            "Add mushrooms, salt and turmeric.",
            "Cook until the mushrooms lose their moisture.",
            "Add crushed pepper and mix well."
        ]
    }
]

# ==========================================
# INGREDIENT ALIASES
# ==========================================

ALIASES = {
    "eggs": "egg",
    "potatoes": "potato",
    "tomatoes": "tomato",
    "onions": "onion",
    "chillies": "chilli",
    "green chillies": "green chilli",
    "cooked rice": "rice",
    "boiled rice": "rice",
    "yogurt": "curd",
    "dahi": "curd",
    "gram flour": "besan",
    "chickpea flour": "besan",
    "flattened rice": "poha",
    "beaten rice": "poha",
    "semolina": "rava",
    "sooji": "rava",
    "suji": "rava",
    "lentils": "dal",
    "toor dal": "dal",
    "pigeon pea": "dal",
    "chicken pieces": "chicken",
    "button mushroom": "mushroom",
    "mushrooms": "mushroom",
    "green beans": "beans",
    "french beans": "beans",
    "chickpea": "chickpeas",
    "chana": "chickpeas",
    "garbanzo beans": "chickpeas"
}


# ==========================================
# INGREDIENT NORMALIZATION
# ==========================================

def normalize(value):
    value = value.lower().strip().replace("_", " ")
    value = re.sub(r"[^a-z0-9 ]", "", value)
    value = re.sub(r"\s+", " ", value)

    if value in ALIASES:
        return ALIASES[value]

    if value.endswith("ies") and len(value) > 4:
        value = value[:-3] + "y"
    elif value.endswith("s") and not value.endswith("ss") and len(value) > 3:
        value = value[:-1]

    return value


# ==========================================
# INGREDIENT MATCHING
# ==========================================

def ingredient_is_available(required, available):
    required = normalize(required)
    available_normalized = {normalize(item) for item in available}

    if required in available_normalized:
        return True

    return any(
        item.endswith(" " + required)
        or item.startswith(required + " ")
        for item in available_normalized
    )


# ==========================================
# RECIPE FILTERING AND RANKING
# ==========================================

def get_recipe_results(user_ingredients, diet_filter, meal_filter, search_text):
    results = []

    for recipe in RECIPES:

        if diet_filter != "All" and recipe["diet"] != diet_filter:
            continue

        if meal_filter != "All" and meal_filter not in recipe["meal"]:
            continue

        if search_text and search_text.lower() not in recipe["name"].lower():
            continue

        matched_required = [
            item for item in recipe["required"]
            if ingredient_is_available(item, user_ingredients)
        ]

        missing = [
            item for item in recipe["required"]
            if not ingredient_is_available(item, user_ingredients)
        ]

        # Show recipes with at least one matching main ingredient.
        if not matched_required:
            continue

        used = [
            item for item in user_ingredients
            if any(
                ingredient_is_available(required, [item])
                for required in recipe["required"]
            ) or any(
                ingredient_is_available(optional, [item])
                for optional in recipe["optional"]
            )
        ]

        # Do not repeat optional ingredients already entered.
        optional_available = [
            item for item in recipe["optional"]
            if not ingredient_is_available(item, user_ingredients)
        ]

        results.append({
            "recipe": recipe,
            "used": used,
            "used_count": len(used),
            "matched_required": matched_required,
            "missing": missing,
            "optional_available": optional_available
        })

    results.sort(
        key=lambda item: (
            -item["used_count"],
            len(item["missing"]),
            item["recipe"]["name"]
        )
    )

    return results


# ==========================================
# DISPLAY RECIPE CARD
# ==========================================

def display_recipe(item, index, user_ingredients):
    recipe = item["recipe"]

    with st.container(border=True):
        st.subheader(f"{index}. {recipe['name']}")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Ingredients used",
            f"{item['used_count']} / {len(user_ingredients)}"
        )
        col2.write(f"**Meal**\n\n{recipe['meal']}")
        col3.write(f"**Difficulty**\n\n{recipe['difficulty']}")
        col4.write(f"**Cooking time**\n\n{recipe['time']}")

        st.write(
            f"**Category:** {recipe['category']}  |  "
            f"**Food preference:** {recipe['diet']}"
        )

        if item["used"]:
            st.write("**Your ingredients used:** " + ", ".join(item["used"]))

        if item["missing"]:
            st.warning(
                "Missing main ingredients: " + ", ".join(item["missing"])
            )
        else:
            st.success("All main ingredients are available!")

        if item["optional_available"]:
            st.write(
                "**Optional additions (if available):** "
                + ", ".join(item["optional_available"])
            )

        with st.expander("View ingredients"):
            st.write("**Main ingredients required:**")
            for ingredient in recipe["required"]:
                st.write(f"• {ingredient}")

            st.write(
                "**Common pantry staples assumed:** "
                "salt, oil, water and basic spices."
            )

            if item["optional_available"]:
                st.write(
                    "**Optional ingredients:** "
                    + ", ".join(item["optional_available"])
                )

        with st.expander("How to prepare"):
            for step_no, step in enumerate(recipe["instructions"], start=1):
                st.write(f"{step_no}. {step}")


# ==========================================
# USER INPUT
# ==========================================

st.subheader("🥗 Ingredients Available at Home")

ingredient_text = st.text_input(
    "Enter ingredients separated by commas",
    placeholder="Example: onion, egg, rice"
)

col1, col2, col3 = st.columns(3)

with col1:
    diet_filter = st.selectbox(
        "Food preference",
        ["All", "Vegetarian", "Non-Vegetarian"]
    )

with col2:
    meal_filter = st.selectbox(
        "Meal type",
        ["All", "Breakfast", "Lunch", "Dinner", "Snack"]
    )

with col3:
    search_text = st.text_input(
        "Search recipe (optional)",
        placeholder="Example: Egg rice"
    )

st.caption(
    "Note: Salt, oil, water and common basic spices are treated as "
    "pantry staples. Optional ingredients are not compulsory."
)


# ==========================================
# FIND RECIPES
# ==========================================

if st.button("Find Recipes", type="primary"):

    raw_items = [
        item.strip()
        for item in ingredient_text.split(",")
        if item.strip()
    ]

    user_ingredients = sorted({
        normalize(item)
        for item in raw_items
        if normalize(item)
    })

    if not user_ingredients:
        st.warning("Please enter at least one valid ingredient.")

    else:
        results = get_recipe_results(
            user_ingredients,
            diet_filter,
            meal_filter,
            search_text.strip()
        )

        if not results:
            st.warning(
                "No related recipes found in the current collection. "
                "Try adding another ingredient or changing the filters."
            )

        else:
            ready = [
                item for item in results
                if len(item["missing"]) == 0
            ]

            almost_ready = [
                item for item in results
                if len(item["missing"]) == 1
            ]

            other_related = [
                item for item in results
                if len(item["missing"]) >= 2
            ]

            st.success(
                f"{len(results)} related recipes found!"
            )

            st.info(
                f"Ready to cook: {len(ready)}  |  "
                f"Almost ready: {len(almost_ready)}  |  "
                f"Other related: {len(other_related)}"
            )

            # READY TO COOK
            st.header("✅ Ready to Cook")

            st.caption(
                "All main ingredients are available. "
                "Common pantry staples are assumed."
            )

            if ready:
                for index, item in enumerate(ready, start=1):
                    display_recipe(item, index, user_ingredients)
            else:
                st.info("No recipes have all their main ingredients yet.")

            # ALMOST READY
            st.header("🟡 Almost Ready")

            st.caption(
                "These recipes need only one more main ingredient."
            )

            if almost_ready:
                for index, item in enumerate(almost_ready, start=1):
                    display_recipe(item, index, user_ingredients)
            else:
                st.info("No almost-ready recipes found.")

            # OTHER RELATED RECIPES
            st.header("🍽️ Other Related Recipes")

            st.caption(
                "These recipes match at least one of your ingredients "
                "but need two or more additional main ingredients."
            )

            if other_related:
                for index, item in enumerate(other_related, start=1):
                    display_recipe(item, index, user_ingredients)
            else:
                st.info("No other related recipes found.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Generative Recipe Creator | Python + Streamlit | "
    "Indian household ingredient-based recipe suggestions"
)
