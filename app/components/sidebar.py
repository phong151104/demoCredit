"""
Sidebar Component for Credit Scoring System
"""
import streamlit as st
from app.config.settings import Settings


def render_sidebar():
    """Render the sidebar with navigation and info"""
    with st.sidebar:
        # Logo and Title
        st.markdown(
            """
            <div style="text-align: center; padding: 1rem 0 2rem 0;">
                <h2 style="color: #4A90D9; font-size: 1.5rem; font-weight: 700; margin-bottom: 0.5rem;">
                    💳 Credit Score
                </h2>
                <p style="color: #B0B8C4; font-size: 0.85rem;">AI-Powered Assessment</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        st.divider()
        
        # Navigation
        st.markdown("### 📍 Navigation")
        page = st.radio(
            "Select Section",
            options=["🎯 Score Assessment", "📊 Analysis", "💬 AI Assistant"],
            label_visibility="collapsed"
        )
        
        st.divider()
        
        # Score Legend
        st.markdown("### 📈 FICO Score Guide")
        
        for category, (min_score, max_score) in Settings.SCORE_CATEGORIES.items():
            color = Settings.SCORE_COLORS[category]
            st.markdown(
                f"""
                <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                    <div style="width: 12px; height: 12px; background-color: {color}; 
                                border-radius: 3px; margin-right: 0.75rem;"></div>
                    <span style="color: #FFFFFF; font-size: 0.9rem; flex: 1;">{category}</span>
                    <span style="color: #B0B8C4; font-size: 0.8rem;">{min_score}-{max_score}</span>
                </div>
                """,
                unsafe_allow_html=True
            )
        
        st.divider()
        
        # Quick Stats
        st.markdown("### 📊 Quick Stats")
        if 'credit_score' in st.session_state and st.session_state.credit_score:
            score = st.session_state.credit_score
            category = Settings.get_score_category(score)
            color = Settings.get_score_color(score)
            
            st.markdown(
                f"""
                <div style="background-color: #1E2433; border-radius: 12px; padding: 1rem; 
                            text-align: center; border: 1px solid #3A4556;">
                    <div style="font-size: 2.5rem; font-weight: 800; color: {color};">{score}</div>
                    <div style="color: #B0B8C4; font-size: 0.85rem; margin-top: 0.25rem;">{category}</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.info("Enter your information to see your score")
        
        st.divider()
        
        # Footer
        st.markdown(
            f"""
            <div style="text-align: center; padding-top: 1rem;">
                <p style="color: #6B7280; font-size: 0.75rem;">
                    Version {Settings.VERSION}<br>
                    Powered by AI & ML
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    return page
