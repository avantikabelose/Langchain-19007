# 🧳 TRAVEL ITINERARY PLANNER - PURE PYTHON (No API Needed)
import streamlit as st
import random

# 🎨 Configure the page
st.set_page_config(
    page_title="🧳 Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# 🎪 Custom CSS for beautiful design
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        color: #4ECDC4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .itinerary-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
    }
    .day-header {
        color: #FFE66D;
        font-size: 1.4rem;
        font-weight: bold;
        margin-top: 1rem;
    }
    .stButton>button {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        border: none;
        padding: 0.5rem 2rem;
        border-radius: 25px;
        font-size: 1.1rem;
    }
</style>
""", unsafe_allow_html=True)


# ✨ Function to generate itinerary
def generate_itinerary(destination, duration, budget, travel_style, companions, interests):
    morning_activities = [
        "Visit a famous landmark 🏛️",
        "Enjoy a local breakfast 🥞",
        "Take a city walking tour 🚶",
        "Explore a museum 🖼️"
    ]
    afternoon_activities = [
        "Try a street food market 🍜",
        "Go shopping 🛍️",
        "Take a boat ride 🚤",
        "Relax at a park 🌳"
    ]
    evening_activities = [
        "Dinner at a traditional restaurant 🍲",
        "Night city lights tour 🌃",
        "Attend a cultural show 🎭",
        "Relax at a rooftop café ☕"
    ]

    itinerary = ""
    for day in range(1, duration + 1):
        morning = random.choice(morning_activities)
        afternoon = random.choice(afternoon_activities)
        evening = random.choice(evening_activities)

        itinerary += f"""
        🌅 **DAY {day}:**
        - Morning ☀️: {morning}
        - Afternoon 🌤️: {afternoon}
        - Evening 🌙: {evening}
        \n"""

    return itinerary


# 🏠 MAIN APPLICATION
def main():
    # Header Section
    st.markdown('<div class="main-header">🧳 Travel Itinerary Planner</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">✨ Plan Your Dream Vacation Instantly!</div>', unsafe_allow_html=True)

    # 🌍 Trip Planning Form
    st.markdown("## 🌍 Tell Me About Your Trip")

    col1, col2 = st.columns(2)

    with col1:
        destination = st.text_input("🏝️ Destination:", placeholder="e.g., Tokyo, Japan")
        duration = st.slider("📅 Trip Duration:", 1, 14, 5)
        budget = st.selectbox("💰 Budget:", ["💰 Budget", "💵 Moderate", "💎 Luxury"])

    with col2:
        travel_style = st.selectbox("🎯 Travel Style:", [
            "🏛️ Cultural & Historical",
            "🏖️ Relaxing Beach",
            "🥾 Adventure & Outdoor",
            "🍜 Food & Culinary",
            "🛍️ Shopping & Urban"
        ])
        companions = st.selectbox("👥 Travel With:", ["🙋 Solo", "👫 Couple", "👨‍👩‍👧‍👦 Family", "👥 Friends"])
        interests = st.text_input("❤️ Special Interests:", placeholder="e.g., temples, hiking, local food")

    # 🚀 Generate Button
    if st.button("🚀 Generate My Itinerary!", use_container_width=True):
        if not destination:
            st.error("❌ Please enter a destination!")
        else:
            with st.spinner("🛫 Crafting your perfect itinerary..."):
                # Generate itinerary (pure Python, no AI)
                itinerary = generate_itinerary(destination, duration, budget, travel_style, companions, interests)

                # ✅ SUCCESS - Display Results
                st.success("🎉 Your Personalized Itinerary is Ready!")

                # Display Trip Summary
                st.markdown("## 📊 Trip Summary")
                summary_cols = st.columns(4)
                with summary_cols[0]:
                    st.metric("📍 Destination", destination)
                with summary_cols[1]:
                    st.metric("📅 Duration", f"{duration} days")
                with summary_cols[2]:
                    st.metric("💰 Budget", budget.split(" ")[1])
                with summary_cols[3]:
                    st.metric("👥 Group", companions)

                # Display the Itinerary
                st.markdown("## 📅 Your Itinerary")
                st.markdown(f'<div class="itinerary-box">{itinerary}</div>', unsafe_allow_html=True)

                # Add Copy Functionality
                st.markdown("### 💾 Copy Your Itinerary")
                st.code(itinerary, language="markdown")


# Run the application
if __name__ == "__main__":
    main()
