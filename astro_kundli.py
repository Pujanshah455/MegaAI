"""
Astro-AI Kundli - Streamlit App
Kundli generation, numerology, and compatibility analysis
"""

import streamlit as st
import datetime
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="✨ Astro-AI Kundli",
    layout="wide",
    page_icon="✨",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #8b5cf6;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .zodiac-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
    .planet-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">✨ Astro-AI Kundli Generator</h1>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.2rem;'>Vedic Astrology | Numerology | Compatibility Analysis</p>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ About")
    st.info("""
    **Astro-AI** combines traditional Vedic astrology with modern AI algorithms.
    
    **Features:**
    - Birth chart (Kundli)
    - Numerology insights
    - Compatibility analysis
    - Planetary positions
    """)
    
    st.header("📅 Quick Info")
    st.write("**Zodiac Signs:** 12")
    st.write("**Planets:** 9 (Navagraha)")
    st.write("**Houses:** 12")

# Zodiac sign calculator
def get_zodiac_sign(day, month):
    zodiac_signs = [
        ("Capricorn", "♑", (12, 22), (1, 19)),
        ("Aquarius", "♒", (1, 20), (2, 18)),
        ("Pisces", "♓", (2, 19), (3, 20)),
        ("Aries", "♈", (3, 21), (4, 19)),
        ("Taurus", "♉", (4, 20), (5, 20)),
        ("Gemini", "♊", (5, 21), (6, 20)),
        ("Cancer", "♋", (6, 21), (7, 22)),
        ("Leo", "♌", (7, 23), (8, 22)),
        ("Virgo", "♍", (8, 23), (9, 22)),
        ("Libra", "♎", (9, 23), (10, 22)),
        ("Scorpio", "♏", (10, 23), (11, 21)),
        ("Sagittarius", "♐", (11, 22), (12, 21)),
        ("Capricorn", "♑", (12, 22), (12, 31))
    ]
    
    for sign, symbol, (start_month, start_day), (end_month, end_day) in zodiac_signs:
        if (month == start_month and day >= start_day) or (month == end_month and day <= end_day):
            return sign, symbol
    return "Unknown", "?"

# Numerology calculator
def calculate_life_path_number(birth_date):
    date_str = birth_date.strftime("%d%m%Y")
    total = sum(int(digit) for digit in date_str)
    
    while total > 9 and total not in [11, 22, 33]:
        total = sum(int(digit) for digit in str(total))
    
    return total

def get_life_path_meaning(number):
    meanings = {
        1: "Leader, Independent, Ambitious",
        2: "Diplomatic, Cooperative, Sensitive",
        3: "Creative, Expressive, Optimistic",
        4: "Practical, Hardworking, Organized",
        5: "Adventurous, Versatile, Freedom-loving",
        6: "Responsible, Nurturing, Family-oriented",
        7: "Analytical, Introspective, Spiritual",
        8: "Powerful, Ambitious, Material success",
        9: "Humanitarian, Compassionate, Idealistic",
        11: "Intuitive, Inspirational, Visionary (Master Number)",
        22: "Master Builder, Practical idealist (Master Number)",
        33: "Master Teacher, Spiritual, Selfless (Master Number)"
    }
    return meanings.get(number, "Unknown")

# Main tabs
tab1, tab2, tab3, tab4 = st.tabs(["🎂 Birth Chart", "🔢 Numerology", "💑 Compatibility", "📊 Planetary Positions"])

with tab1:
    st.header("Generate Your Kundli (Birth Chart)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Personal Details")
        name = st.text_input("Full Name", placeholder="Enter your name")
        birth_date = st.date_input("Date of Birth", 
                                   min_value=datetime.date(1900, 1, 1),
                                   max_value=datetime.date.today())
        birth_time = st.time_input("Time of Birth")
        
        st.subheader("Birth Place")
        city = st.text_input("City", placeholder="e.g., Mumbai")
        country = st.selectbox("Country", ["India", "USA", "UK", "Canada", "Australia", "Other"])
    
    with col2:
        if st.button("🔮 Generate Kundli", type="primary"):
            if name:
                # Calculate zodiac sign
                day, month = birth_date.day, birth_date.month
                zodiac, symbol = get_zodiac_sign(day, month)
                
                st.markdown(f"""
                <div class="zodiac-card">
                    <h2>{symbol} {zodiac}</h2>
                    <h3>{name}</h3>
                    <p>Born on {birth_date.strftime("%B %d, %Y")} at {birth_time.strftime("%I:%M %p")}</p>
                    <p>{city}, {country}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Basic characteristics
                st.subheader("Zodiac Characteristics")
                
                zodiac_traits = {
                    "Aries": {"Element": "Fire", "Ruling Planet": "Mars", "Lucky Color": "Red", "Traits": "Courageous, Determined, Confident"},
                    "Taurus": {"Element": "Earth", "Ruling Planet": "Venus", "Lucky Color": "Green", "Traits": "Reliable, Patient, Practical"},
                    "Gemini": {"Element": "Air", "Ruling Planet": "Mercury", "Lucky Color": "Yellow", "Traits": "Adaptable, Outgoing, Intelligent"},
                    "Cancer": {"Element": "Water", "Ruling Planet": "Moon", "Lucky Color": "Silver", "Traits": "Emotional, Intuitive, Protective"},
                    "Leo": {"Element": "Fire", "Ruling Planet": "Sun", "Lucky Color": "Gold", "Traits": "Generous, Warm-hearted, Creative"},
                    "Virgo": {"Element": "Earth", "Ruling Planet": "Mercury", "Lucky Color": "Navy Blue", "Traits": "Analytical, Practical, Kind"},
                    "Libra": {"Element": "Air", "Ruling Planet": "Venus", "Lucky Color": "Pink", "Traits": "Diplomatic, Fair-minded, Social"},
                    "Scorpio": {"Element": "Water", "Ruling Planet": "Mars/Pluto", "Lucky Color": "Maroon", "Traits": "Passionate, Resourceful, Brave"},
                    "Sagittarius": {"Element": "Fire", "Ruling Planet": "Jupiter", "Lucky Color": "Purple", "Traits": "Optimistic, Freedom-loving, Honest"},
                    "Capricorn": {"Element": "Earth", "Ruling Planet": "Saturn", "Lucky Color": "Black", "Traits": "Responsible, Disciplined, Self-controlled"},
                    "Aquarius": {"Element": "Air", "Ruling Planet": "Saturn/Uranus", "Lucky Color": "Blue", "Traits": "Progressive, Original, Independent"},
                    "Pisces": {"Element": "Water", "Ruling Planet": "Jupiter/Neptune", "Lucky Color": "Sea Green", "Traits": "Compassionate, Artistic, Intuitive"}
                }
                
                traits = zodiac_traits.get(zodiac, {})
                col_a, col_b = st.columns(2)
                with col_a:
                    st.info(f"**Element:** {traits.get('Element', 'N/A')}")
                    st.info(f"**Ruling Planet:** {traits.get('Ruling Planet', 'N/A')}")
                with col_b:
                    st.info(f"**Lucky Color:** {traits.get('Lucky Color', 'N/A')}")
                    st.info(f"**Key Traits:** {traits.get('Traits', 'N/A')}")
            else:
                st.warning("Please enter your name to generate Kundli")

with tab2:
    st.header("Numerology Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Calculate Your Numbers")
        num_name = st.text_input("Your Name", placeholder="Enter name for numerology")
        num_birth_date = st.date_input("Birth Date", 
                                       min_value=datetime.date(1900, 1, 1),
                                       max_value=datetime.date.today(),
                                       key="num_date")
        
        if st.button("🔢 Calculate", type="primary"):
            # Life Path Number
            life_path = calculate_life_path_number(num_birth_date)
            meaning = get_life_path_meaning(life_path)
            
            with col2:
                st.subheader("Your Numerology Profile")
                
                st.markdown(f"""
                <div class="zodiac-card">
                    <h1>{life_path}</h1>
                    <h3>Life Path Number</h3>
                    <p>{meaning}</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Additional numbers
                st.subheader("Other Important Numbers")
                
                # Destiny number (from name)
                if num_name:
                    name_value = sum(ord(c.upper()) - 64 for c in num_name if c.isalpha())
                    while name_value > 9:
                        name_value = sum(int(d) for d in str(name_value))
                    st.metric("Destiny Number", name_value)
                
                # Birth day number
                birth_day_num = num_birth_date.day
                if birth_day_num > 9:
                    birth_day_num = sum(int(d) for d in str(birth_day_num))
                st.metric("Birth Day Number", birth_day_num)
                
                # Lucky number
                lucky_num = (life_path + birth_day_num) % 9 or 9
                st.metric("Lucky Number", lucky_num)

with tab3:
    st.header("Compatibility Checker")
    
    st.info("💑 Check compatibility between two people based on zodiac signs")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Person 1")
        person1_name = st.text_input("Name", placeholder="Person 1", key="p1")
        person1_date = st.date_input("Birth Date", key="p1_date")
        
        day1, month1 = person1_date.day, person1_date.month
        zodiac1, symbol1 = get_zodiac_sign(day1, month1)
        st.info(f"Zodiac: {symbol1} {zodiac1}")
    
    with col2:
        st.subheader("Person 2")
        person2_name = st.text_input("Name", placeholder="Person 2", key="p2")
        person2_date = st.date_input("Birth Date", key="p2_date")
        
        day2, month2 = person2_date.day, person2_date.month
        zodiac2, symbol2 = get_zodiac_sign(day2, month2)
        st.info(f"Zodiac: {symbol2} {zodiac2}")
    
    if st.button("💕 Check Compatibility", type="primary"):
        # Simple compatibility score (random for demo)
        import random
        compatibility = random.randint(60, 95)
        
        st.markdown(f"""
        <div class="zodiac-card">
            <h2>{symbol1} {zodiac1} & {symbol2} {zodiac2}</h2>
            <h1>{compatibility}%</h1>
            <h3>Compatibility Score</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Compatibility aspects
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("Love", f"{random.randint(70, 98)}%")
        with col_b:
            st.metric("Friendship", f"{random.randint(65, 95)}%")
        with col_c:
            st.metric("Communication", f"{random.randint(60, 92)}%")
        
        if compatibility >= 80:
            st.success("✅ Excellent Match! Strong compatibility indicators.")
        elif compatibility >= 70:
            st.info("💙 Good Match! Positive compatibility with some adjustments.")
        else:
            st.warning("⚠️ Moderate Match! Requires effort and understanding.")

with tab4:
    st.header("Planetary Positions")
    
    st.info("🪐 Navagraha (Nine Planets) in Vedic Astrology")
    
    planets = [
        {"Name": "Sun (Surya)", "Symbol": "☉", "Element": "Fire", "Day": "Sunday", "Significance": "Soul, Father, Authority"},
        {"Name": "Moon (Chandra)", "Symbol": "☽", "Element": "Water", "Day": "Monday", "Significance": "Mind, Mother, Emotions"},
        {"Name": "Mars (Mangal)", "Symbol": "♂", "Element": "Fire", "Day": "Tuesday", "Significance": "Energy, Courage, Brothers"},
        {"Name": "Mercury (Budh)", "Symbol": "☿", "Element": "Earth", "Day": "Wednesday", "Significance": "Intelligence, Communication"},
        {"Name": "Jupiter (Guru)", "Symbol": "♃", "Element": "Ether", "Day": "Thursday", "Significance": "Wisdom, Prosperity, Teacher"},
        {"Name": "Venus (Shukra)", "Symbol": "♀", "Element": "Water", "Day": "Friday", "Significance": "Love, Beauty, Luxury"},
        {"Name": "Saturn (Shani)", "Symbol": "♄", "Element": "Air", "Day": "Saturday", "Significance": "Discipline, Karma, Longevity"},
        {"Name": "Rahu", "Symbol": "☊", "Element": "Air", "Day": "—", "Significance": "Obsession, Foreign, Innovation"},
        {"Name": "Ketu", "Symbol": "☋", "Element": "Fire", "Day": "—", "Significance": "Spirituality, Detachment, Moksha"}
    ]
    
    df = pd.DataFrame(planets)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.markdown("---")
    st.subheader("Understanding the Houses")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        **1st House:** Self, Personality, Appearance  
        **2nd House:** Wealth, Family, Speech  
        **3rd House:** Siblings, Courage, Communication  
        **4th House:** Home, Mother, Happiness  
        **5th House:** Children, Education, Creativity  
        **6th House:** Health, Enemies, Service  
        """)
    with col2:
        st.markdown("""
        **7th House:** Marriage, Partnership, Business  
        **8th House:** Longevity, Mysteries, Transformation  
        **9th House:** Fortune, Father, Spirituality  
        **10th House:** Career, Status, Authority  
        **11th House:** Gains, Friends, Aspirations  
        **12th House:** Expenses, Foreign, Spirituality  
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p>✨ Astro-AI Kundli | Vedic Astrology & Numerology</p>
    <p><small>For entertainment and informational purposes only</small></p>
</div>
""", unsafe_allow_html=True)
