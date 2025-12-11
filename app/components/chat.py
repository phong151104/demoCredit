"""
Chat Component for Credit Scoring System
"""
import streamlit as st
from typing import List, Dict
from datetime import datetime


def render_chat_section():
    """Render the AI chat assistant section"""
    
    st.markdown(
        """
        <div class="custom-card">
            <h3 style="color: #FFFFFF; font-size: 1.25rem; margin-bottom: 0.5rem;">
                💬 AI Credit Assistant
            </h3>
            <p style="color: #B0B8C4; font-size: 0.85rem;">
                Ask questions about your credit score, get personalized advice, and learn how to improve
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Initialize chat history
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = [
            {
                "role": "assistant",
                "content": "👋 Hello! I'm your AI Credit Assistant powered by Gemini. I can help you understand your credit score, explain what factors affect it, and provide personalized tips to improve your creditworthiness. How can I assist you today?",
                "timestamp": datetime.now().strftime("%H:%M")
            }
        ]
    
    # Chat container
    chat_container = st.container()
    
    with chat_container:
        # Display chat messages
        for message in st.session_state.chat_messages:
            render_chat_message(
                message["content"],
                message["role"],
                message.get("timestamp", "")
            )
    
    # Chat input
    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([6, 1])
    
    with col1:
        user_input = st.text_input(
            "Type your message...",
            key="chat_input",
            placeholder="Ask about your credit score, tips for improvement, etc.",
            label_visibility="collapsed"
        )
    
    with col2:
        send_button = st.button("Send 📤", use_container_width=True)
    
    if send_button and user_input:
        # Add user message
        st.session_state.chat_messages.append({
            "role": "user",
            "content": user_input,
            "timestamp": datetime.now().strftime("%H:%M")
        })
        
        # Generate AI response (mock for now)
        ai_response = generate_mock_response(user_input)
        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": ai_response,
            "timestamp": datetime.now().strftime("%H:%M")
        })
        
        st.rerun()
    
    # Quick action buttons
    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
    st.markdown("**Quick Questions:**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📈 How to improve?", use_container_width=True):
            add_quick_question("How can I improve my credit score?")
    
    with col2:
        if st.button("📊 Explain my score", use_container_width=True):
            add_quick_question("Can you explain what factors are affecting my score?")
    
    with col3:
        if st.button("💡 Best practices", use_container_width=True):
            add_quick_question("What are the best practices for maintaining a good credit score?")


def render_chat_message(content: str, role: str, timestamp: str = ""):
    """Render a single chat message"""
    
    if role == "user":
        st.markdown(
            f"""
            <div style="display: flex; justify-content: flex-end; margin-bottom: 1rem;">
                <div style="background: linear-gradient(135deg, #4A90D9 0%, #6BA3E0 100%); 
                            padding: 1rem 1.25rem; border-radius: 16px 16px 4px 16px; 
                            max-width: 80%; box-shadow: 0 2px 8px rgba(74, 144, 217, 0.3);">
                    <p style="color: #FFFFFF; margin: 0; font-size: 0.95rem; line-height: 1.5;">{content}</p>
                    <span style="color: rgba(255,255,255,0.6); font-size: 0.7rem; display: block; 
                                 text-align: right; margin-top: 0.5rem;">{timestamp}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f"""
            <div style="display: flex; justify-content: flex-start; margin-bottom: 1rem;">
                <div style="background-color: #252B3B; border: 1px solid #3A4556; 
                            padding: 1rem 1.25rem; border-radius: 16px 16px 16px 4px; 
                            max-width: 80%;">
                    <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                        <span style="font-size: 1.25rem; margin-right: 0.5rem;">🤖</span>
                        <span style="color: #4A90D9; font-weight: 600; font-size: 0.85rem;">AI Assistant</span>
                    </div>
                    <p style="color: #FFFFFF; margin: 0; font-size: 0.95rem; line-height: 1.6;">{content}</p>
                    <span style="color: #6B7280; font-size: 0.7rem; display: block; margin-top: 0.5rem;">{timestamp}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


def add_quick_question(question: str):
    """Add a quick question to the chat"""
    st.session_state.chat_messages.append({
        "role": "user",
        "content": question,
        "timestamp": datetime.now().strftime("%H:%M")
    })
    
    response = generate_mock_response(question)
    st.session_state.chat_messages.append({
        "role": "assistant",
        "content": response,
        "timestamp": datetime.now().strftime("%H:%M")
    })
    
    st.rerun()


def generate_mock_response(user_input: str) -> str:
    """Generate a mock AI response (will be replaced with Gemini API)"""
    
    user_input_lower = user_input.lower()
    
    # Get current score from session state
    current_score = st.session_state.get("credit_score", 700)
    
    if "improve" in user_input_lower or "increase" in user_input_lower:
        return f"""Based on your current score of {current_score}, here are personalized recommendations to improve:

**🎯 High Impact Actions:**
1. **Reduce Credit Utilization** - Aim to keep it below 30%. This can boost your score by 20-50 points.
2. **Pay Bills On Time** - Set up automatic payments to never miss a due date.
3. **Don't Close Old Accounts** - Length of credit history matters.

**📅 Timeline:**
- Short-term (1-3 months): Focus on reducing utilization
- Medium-term (3-6 months): Build consistent payment history
- Long-term (6-12 months): Diversify credit mix

Would you like more specific advice on any of these areas?"""

    elif "explain" in user_input_lower or "factor" in user_input_lower or "affect" in user_input_lower:
        return f"""Your credit score of {current_score} is influenced by these key factors:

**📊 Factor Breakdown:**
1. **Payment History (35%)** - Your track record of on-time payments
2. **Credit Utilization (30%)** - How much of your available credit you're using
3. **Credit History Length (15%)** - How long you've had credit accounts
4. **Credit Mix (10%)** - Variety of credit types (cards, loans, etc.)
5. **New Credit (10%)** - Recent credit inquiries and new accounts

Based on the SHAP analysis, your strongest factors are [Payment History] and areas to improve include [Credit Utilization].

Would you like me to explain any specific factor in more detail?"""

    elif "best practice" in user_input_lower or "maintain" in user_input_lower or "tips" in user_input_lower:
        return """**🌟 Credit Score Best Practices:**

1. **Always Pay On Time** ⏰
   - Set up autopay for at least minimum payments
   - Use calendar reminders for due dates

2. **Keep Utilization Low** 📉
   - Stay below 30% overall
   - Below 10% is ideal for top scores

3. **Monitor Your Credit** 👀
   - Check reports annually for errors
   - Use credit monitoring services

4. **Be Strategic About New Credit** 🎯
   - Only apply when necessary
   - Space out applications

5. **Keep Old Accounts Open** 📅
   - Even if unused, they help your average age

Would you like me to elaborate on any of these practices?"""

    elif "loan" in user_input_lower or "mortgage" in user_input_lower or "approval" in user_input_lower:
        if current_score >= 740:
            return f"""With your score of {current_score}, you're in an excellent position for loan approval! 🎉

**Your Advantages:**
- ✅ Qualify for the best interest rates
- ✅ Higher approval chances
- ✅ Better loan terms and conditions

**For Mortgages:**
- You likely qualify for conventional loans
- Expected rates: Prime rates available
- Down payment flexibility

Would you like tips on maximizing your loan application?"""
        else:
            return f"""With a score of {current_score}, here's your loan outlook:

**Current Standing:**
- Approval is possible but rates may be higher
- Some lenders may require additional documentation

**To Improve Your Position:**
1. Work on raising your score to 740+ for best rates
2. Save for a larger down payment
3. Reduce existing debt before applying

Would you like specific strategies to improve before applying?"""

    else:
        return f"""Thanks for your question! I'm here to help with anything related to your credit score of {current_score}.

**I can help you with:**
- 📈 Strategies to improve your score
- 📊 Understanding what affects your score
- 💳 Credit card and loan advice
- 🎯 Personalized recommendations
- 📚 Credit education and best practices

What specific aspect would you like to explore?"""


def clear_chat_history():
    """Clear the chat history"""
    st.session_state.chat_messages = [
        {
            "role": "assistant",
            "content": "👋 Chat history cleared! How can I help you today?",
            "timestamp": datetime.now().strftime("%H:%M")
        }
    ]
