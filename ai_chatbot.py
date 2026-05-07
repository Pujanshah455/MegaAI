"""
AI Chatbot - Streamlit App
Conversational AI for intelligent chat interactions
"""

import streamlit as st
import datetime
import random

# Page configuration
st.set_page_config(
    page_title="💬 AI Chatbot",
    layout="wide",
    page_icon="💬",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #667eea;
        text-align: center;
        margin-bottom: 1rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: 20%;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        font-family: Arial, sans-serif;
        line-height: 1.5;
    }
    .bot-message {
        background: #e9ecef;
        color: #212529;
        border-left: 4px solid #667eea;
        margin-right: 20%;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'conversation_started' not in st.session_state:
    st.session_state.conversation_started = False

# Header
st.markdown('<h1 class="main-header">💬 AI Chatbot</h1>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.2rem;'>Your Intelligent Conversation Partner</p>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Chatbot Settings")
    
    personality = st.selectbox(
        "Chatbot Personality",
        ["Friendly", "Professional", "Humorous", "Educational"]
    )
    
    response_length = st.select_slider(
        "Response Length",
        options=["Brief", "Moderate", "Detailed"],
        value="Moderate"
    )
    
    st.markdown("---")
    st.header("📊 Statistics")
    st.metric("Messages Sent", len([m for m in st.session_state.messages if m['role'] == 'user']))
    st.metric("Bot Responses", len([m for m in st.session_state.messages if m['role'] == 'assistant']))
    
    st.markdown("---")
    if st.button("🔄 Clear Chat History"):
        st.session_state.messages = []
        st.session_state.conversation_started = False
        st.rerun()
    
    st.markdown("---")
    st.header("💡 Features")
    st.info("""
    - Natural conversation
    - Context awareness
    - Multi-turn dialogue
    - Various personalities
    """)

# Predefined responses based on keywords
def get_bot_response(user_message, personality):
    user_lower = user_message.lower()
    
    # Greeting responses
    if any(word in user_lower for word in ['hello', 'hi', 'hey', 'greetings']):
        greetings = {
            "Friendly": "Hello! 👋 How can I help you today?",
            "Professional": "Good day. How may I assist you?",
            "Humorous": "Well hello there! Ready for some awesome conversation? 😄",
            "Educational": "Greetings! I'm here to help you learn. What would you like to know?"
        }
        return greetings.get(personality, "Hello!")
    
    # How are you
    elif any(phrase in user_lower for phrase in ['how are you', 'how r u', 'how are u']):
        responses = {
            "Friendly": "I'm doing great, thank you for asking! How about you? 😊",
            "Professional": "I am functioning optimally. How may I assist you today?",
            "Humorous": "I'm fantastic! Living my best AI life! How are you doing? 🎉",
            "Educational": "As an AI, I don't have feelings, but I'm ready to help you learn!"
        }
        return responses.get(personality, "I'm doing well, thanks!")
    
    # Help/Capability questions
    elif any(word in user_lower for word in ['help', 'what can you do', 'capabilities']):
        return """I can help you with various tasks:
        
✅ **General Conversation** - Chat about anything
✅ **Information** - Answer questions on various topics
✅ **Advice** - Provide guidance and suggestions
✅ **Learning** - Explain concepts and ideas
✅ **Problem Solving** - Help think through challenges

What would you like to talk about?"""
    
    # Weather
    elif 'weather' in user_lower:
        return "I don't have real-time weather data, but I'd recommend checking a weather app or website for accurate forecasts! ⛅"
    
    # Time/Date
    elif any(word in user_lower for word in ['time', 'date', 'today']):
        now = datetime.datetime.now()
        return f"Today is {now.strftime('%A, %B %d, %Y')} and the current time is {now.strftime('%I:%M %p')} 🕐"
    
    # Jokes
    elif 'joke' in user_lower:
        jokes = [
            "Why don't programmers like nature? It has too many bugs! 🐛",
            "Why did the AI go to school? To improve its learning algorithms! 📚",
            "What's an AI's favorite snack? Computer chips! 🍟",
            "Why was the computer cold? It left its Windows open! 🪟"
        ]
        return random.choice(jokes)
    
    # Thank you
    elif any(phrase in user_lower for phrase in ['thank you', 'thanks', 'thx']):
        thanks_responses = {
            "Friendly": "You're very welcome! Happy to help! 😊",
            "Professional": "You're welcome. Is there anything else I can assist with?",
            "Humorous": "No problemo! That's what I'm here for! 🎯",
            "Educational": "You're welcome! Remember, learning is a continuous journey!"
        }
        return thanks_responses.get(personality, "You're welcome!")
    
    # Name question
    elif any(phrase in user_lower for phrase in ['your name', 'who are you', 'what are you']):
        return "I'm an AI Chatbot, part of the MegaAI system! I'm here to chat and help you with various tasks. 🤖"
    
    # Goodbye
    elif any(word in user_lower for word in ['bye', 'goodbye', 'see you', 'farewell']):
        goodbyes = {
            "Friendly": "Goodbye! It was nice chatting with you! Take care! 👋",
            "Professional": "Goodbye. Feel free to return if you need assistance.",
            "Humorous": "Catch you later, alligator! 🐊",
            "Educational": "Farewell! Keep learning and growing!"
        }
        return goodbyes.get(personality, "Goodbye!")
    
    # Learning/Study
    elif any(word in user_lower for word in ['learn', 'study', 'education']):
        return """Great question about learning! Here are some tips:

📚 **Effective Learning Strategies:**
1. **Active Recall** - Test yourself regularly
2. **Spaced Repetition** - Review material over time
3. **Practice** - Apply what you learn
4. **Teach Others** - Best way to solidify knowledge
5. **Stay Curious** - Ask questions!

What specific topic would you like to learn about?"""
    
    # Technology
    elif any(word in user_lower for word in ['ai', 'machine learning', 'technology', 'programming']):
        return """Technology and AI are fascinating fields! 

🤖 **Key Areas:**
- **Artificial Intelligence** - Machines that can think and learn
- **Machine Learning** - Algorithms that improve from data
- **Deep Learning** - Neural networks inspired by the brain
- **Natural Language Processing** - Understanding human language

Are you interested in learning more about any specific area?"""
    
    # Default response
    else:
        default_responses = {
            "Friendly": "That's interesting! Tell me more about that. I'd love to hear your thoughts! 😊",
            "Professional": "I understand. Could you please elaborate on that point?",
            "Humorous": "Ooh, spicy topic! Hit me with more details! 🌶️",
            "Educational": "Interesting point! Let's explore this further. What specific aspect interests you?"
        }
        return default_responses.get(personality, "I see. Can you tell me more about that?")

# Main chat interface
st.markdown("---")

# Display welcome message if conversation not started
if not st.session_state.conversation_started:
    st.info("""
    👋 **Welcome to AI Chatbot!**
    
    Start a conversation by typing a message below. I can help you with:
    - General questions and answers
    - Learning and education
    - Problem-solving
    - Casual conversation
    
    Try asking: *"What can you do?"* or *"Tell me a joke!"*
    """)

# Display chat messages
for message in st.session_state.messages:
    if message['role'] == 'user':
        st.markdown(f"""
        <div class="chat-message user-message">
            <strong>You:</strong><br>{message['content']}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="chat-message bot-message">
            <strong>🤖 AI Bot:</strong><br>{message['content']}
        </div>
        """, unsafe_allow_html=True)

# Chat input
st.markdown("---")
col1, col2 = st.columns([5, 1])

with col1:
    user_input = st.text_input(
        "Your message:",
        placeholder="Type your message here...",
        key="user_input",
        label_visibility="collapsed"
    )

with col2:
    send_button = st.button("Send 📤", type="primary", use_container_width=True)

# Handle send
if send_button and user_input:
    # Add user message
    st.session_state.messages.append({
        'role': 'user',
        'content': user_input,
        'timestamp': datetime.datetime.now()
    })
    
    # Get bot response
    bot_response = get_bot_response(user_input, personality)
    
    # Add bot response
    st.session_state.messages.append({
        'role': 'assistant',
        'content': bot_response,
        'timestamp': datetime.datetime.now()
    })
    
    st.session_state.conversation_started = True
    
    # Rerun to update chat
    st.rerun()

# Quick suggestion buttons
if len(st.session_state.messages) == 0:
    st.markdown("### 💡 Quick Suggestions:")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("👋 Say Hello"):
            st.session_state.messages.append({'role': 'user', 'content': 'Hello!', 'timestamp': datetime.datetime.now()})
            st.session_state.messages.append({'role': 'assistant', 'content': get_bot_response('Hello!', personality), 'timestamp': datetime.datetime.now()})
            st.session_state.conversation_started = True
            st.rerun()
    
    with col2:
        if st.button("🤔 What can you do?"):
            st.session_state.messages.append({'role': 'user', 'content': 'What can you do?', 'timestamp': datetime.datetime.now()})
            st.session_state.messages.append({'role': 'assistant', 'content': get_bot_response('What can you do?', personality), 'timestamp': datetime.datetime.now()})
            st.session_state.conversation_started = True
            st.rerun()
    
    with col3:
        if st.button("😄 Tell me a joke"):
            st.session_state.messages.append({'role': 'user', 'content': 'Tell me a joke', 'timestamp': datetime.datetime.now()})
            st.session_state.messages.append({'role': 'assistant', 'content': get_bot_response('Tell me a joke', personality), 'timestamp': datetime.datetime.now()})
            st.session_state.conversation_started = True
            st.rerun()
    
    with col4:
        if st.button("📚 Help me learn"):
            st.session_state.messages.append({'role': 'user', 'content': 'Help me learn', 'timestamp': datetime.datetime.now()})
            st.session_state.messages.append({'role': 'assistant', 'content': get_bot_response('Help me learn', personality), 'timestamp': datetime.datetime.now()})
            st.session_state.conversation_started = True
            st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666;">
    <p>💬 AI Chatbot | Intelligent Conversation Assistant</p>
    <p><small>Powered by rule-based AI | For demonstration purposes</small></p>
</div>
""", unsafe_allow_html=True)
