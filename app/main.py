"""
Credit Scoring System - Main Streamlit Application
Advanced Risk Assessment & Prediction Platform
"""
import streamlit as st
import sys
from pathlib import Path

# Add the project root to the path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from app.config.settings import Settings
from app.config.theme import ThemeConfig
from app.components import (
    render_header,
    render_sidebar,
    render_score_display,
    render_input_form,
    render_shap_explanation,
    render_shap_chart,
    render_chat_section,
    render_explanation_section
)
from app.components.shap_display import render_shap_summary, render_shap_waterfall
from app.services.scoring_service import scoring_service
from app.services.shap_service import shap_service
from app.services.gemini_service import gemini_service
from app.utils.validators import validate_user_inputs, sanitize_inputs, get_default_inputs


# Page configuration
st.set_page_config(
    page_title=Settings.APP_NAME,
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom theme CSS
st.markdown(ThemeConfig.get_custom_css(), unsafe_allow_html=True)


def initialize_session_state():
    """Initialize session state variables"""
    if "credit_score" not in st.session_state:
        st.session_state.credit_score = None
    if "shap_values" not in st.session_state:
        st.session_state.shap_values = None
    if "user_inputs" not in st.session_state:
        st.session_state.user_inputs = get_default_inputs()
    if "feature_contributions" not in st.session_state:
        st.session_state.feature_contributions = None
    if "score_calculated" not in st.session_state:
        st.session_state.score_calculated = False


def main():
    """Main application entry point"""
    
    # Initialize session state
    initialize_session_state()
    
    # Render sidebar and get current page
    page = render_sidebar()
    
    # Render main header
    render_header()
    
    # Route to appropriate page
    if page == "🎯 Score Assessment":
        render_assessment_page()
    elif page == "📊 Analysis":
        render_analysis_page()
    elif page == "💬 AI Assistant":
        render_chat_page()


def render_assessment_page():
    """Render the main assessment page"""
    
    st.markdown(
        """
        <div style="margin-bottom: 2rem;">
            <h2 style="color: #FFFFFF; font-size: 1.75rem; margin-bottom: 0.5rem;">
                🎯 Credit Score Assessment
            </h2>
            <p style="color: #B0B8C4;">
                Enter your financial information below to get your personalized credit score analysis
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Two-column layout - điều chỉnh tỷ lệ cho cột phải rộng hơn
    col1, col2 = st.columns([1.5, 1])
    
    with col1:
        # Input form
        user_inputs = render_input_form()
        
        # Calculate button
        st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
        
        col_btn1, col_btn2, col_btn3 = st.columns([1.2, 0.8, 2])
        
        with col_btn1:
            calculate_btn = st.button("🔍 Calculate Score", type="primary", use_container_width=True)
        
        with col_btn2:
            reset_btn = st.button("🔄 Reset", use_container_width=True)
        
        if reset_btn:
            st.session_state.credit_score = None
            st.session_state.shap_values = None
            st.session_state.score_calculated = False
            st.rerun()
        
        if calculate_btn:
            # Validate inputs
            is_valid, errors = validate_user_inputs(user_inputs)
            
            if not is_valid:
                for error in errors:
                    st.error(f"❌ {error}")
            else:
                # Sanitize and calculate
                sanitized = sanitize_inputs(user_inputs)
                st.session_state.user_inputs = sanitized
                
                # Calculate score
                with st.spinner("Analyzing your credit profile..."):
                    score, contributions = scoring_service.calculate_score(sanitized)
                    shap_values = shap_service.calculate_shap_values(sanitized, contributions)
                    
                    # Store in session state
                    st.session_state.credit_score = score
                    st.session_state.feature_contributions = contributions
                    st.session_state.shap_values = shap_values
                    st.session_state.score_calculated = True
                
                st.success("✅ Score calculated successfully!")
                st.rerun()
    
    with col2:
        # Score display
        if st.session_state.score_calculated and st.session_state.credit_score:
            render_score_display(st.session_state.credit_score)
            
            # Quick insights
            st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
            
            score_factors = scoring_service.get_score_factors(st.session_state.credit_score)
            
            st.markdown(
                f"""
                <div style="background-color: #1E2433; border: 1px solid #3A4556; 
                            border-radius: 12px; padding: 1.5rem; margin-top: 1.5rem;">
                    <h4 style="color: #FFFFFF; margin-bottom: 1rem; font-size: 1.1rem;">📋 Quick Summary</h4>
                    <div style="margin-bottom: 0.75rem; display: flex; justify-content: space-between;">
                        <span style="color: #B0B8C4; font-size: 0.9rem;">Approval Likelihood:</span>
                        <span style="color: #4A90D9; font-weight: 600; font-size: 0.9rem;">
                            {score_factors['approval_likelihood']}
                        </span>
                    </div>
                    <div style="margin-bottom: 0.75rem; display: flex; justify-content: space-between;">
                        <span style="color: #B0B8C4; font-size: 0.9rem;">Interest Rate Tier:</span>
                        <span style="color: #4A90D9; font-weight: 600; font-size: 0.9rem;">
                            {score_factors['interest_rate_tier']}
                        </span>
                    </div>
                    <div style="display: flex; justify-content: space-between;">
                        <span style="color: #B0B8C4; font-size: 0.9rem;">Loan Options:</span>
                        <span style="color: #4A90D9; font-weight: 600; font-size: 0.9rem;">
                            {score_factors['loan_options'][:25]}...
                        </span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            # Placeholder when no score
            st.markdown(
                """
                <div style="background: linear-gradient(135deg, #1A1F2E 0%, #252B3B 100%); 
                            border-radius: 20px; padding: 2.5rem; text-align: center; 
                            border: 1px solid #3A4556; opacity: 0.5;">
                    <div style="margin-bottom: 1rem;">
                        <span style="color: #6B7280; font-size: 0.9rem;">YOUR CREDIT SCORE</span>
                    </div>
                    <div style="font-size: 4rem; color: #3A4556; font-weight: 800;">---</div>
                    <div style="color: #3A4556; font-size: 1.25rem;">Waiting for data</div>
                    <p style="color: #6B7280; margin-top: 1.5rem; font-size: 0.9rem;">
                        Fill in your information and click "Calculate Score" to see your result
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )


def render_analysis_page():
    """Render the analysis page with SHAP explanations"""
    
    st.markdown(
        """
        <div style="margin-bottom: 2rem;">
            <h2 style="color: #FFFFFF; font-size: 1.75rem; margin-bottom: 0.5rem;">
                📊 Detailed Analysis
            </h2>
            <p style="color: #B0B8C4;">
                Understand what factors influence your score and how to improve
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    if not st.session_state.score_calculated or not st.session_state.credit_score:
        st.warning("⚠️ Please calculate your score first in the 'Score Assessment' section.")
        return
    
    score = st.session_state.credit_score
    shap_values = st.session_state.shap_values
    user_inputs = st.session_state.user_inputs
    
    # Score summary at top
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        category = Settings.get_score_category(score)
        color = Settings.get_score_color(score)
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-value" style="color: {color};">{score}</div>
                <div class="metric-label">Your Score ({category})</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        positive_count = len([v for v in shap_values.values() if v > 0])
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-value" style="color: #00C851;">{positive_count}</div>
                <div class="metric-label">Positive Factors</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col3:
        negative_count = len([v for v in shap_values.values() if v < 0])
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-value" style="color: #FF4444;">{negative_count}</div>
                <div class="metric-label">Areas to Improve</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    st.markdown("<div style='height: 2rem;'></div>", unsafe_allow_html=True)
    
    # Tabs for different analyses
    tab1, tab2, tab3 = st.tabs(["🔍 Feature Impact", "📈 Score Breakdown", "💡 Recommendations"])
    
    with tab1:
        # Format SHAP values for display
        formatted_shap = shap_service.format_shap_for_display(shap_values)
        
        # Render visual chart first
        render_shap_chart(formatted_shap)
        
        # Then detailed breakdown
        render_shap_explanation(formatted_shap)
        
        st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
        render_shap_summary(formatted_shap)
    
    with tab2:
        # Waterfall chart
        render_shap_waterfall(
            base_score=670,  # Base score
            shap_values=shap_service.format_shap_for_display(shap_values),
            final_score=score
        )
    
    with tab3:
        # AI-powered recommendations header
        st.markdown(
            """
            <div style="background-color: #1E2433; border: 1px solid #3A4556; 
                        border-radius: 12px; padding: 1.5rem; margin-bottom: 1.5rem;">
                <h3 style="color: #FFFFFF; font-size: 1.25rem; margin-bottom: 0.5rem;">
                    🤖 AI-Powered Analysis
                </h3>
                <p style="color: #B0B8C4; font-size: 0.85rem; margin: 0;">
                    Personalized insights and recommendations powered by Gemini AI
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Button to generate AI explanation
        col_btn1, col_btn2, col_btn3 = st.columns([1.5, 1, 2.5])
        
        with col_btn1:
            if st.button("✨ Generate AI Analysis", type="primary", use_container_width=True):
                with st.spinner("🧠 AI is analyzing your credit profile..."):
                    # Initialize Gemini if not already
                    if not gemini_service._initialized:
                        gemini_service.initialize()
                    
                    # Generate explanation
                    ai_explanation = gemini_service.generate_score_explanation(score, shap_values, user_inputs)
                    st.session_state.ai_explanation = ai_explanation
                    
                    # Generate tips
                    ai_tips = gemini_service.generate_improvement_tips(score, shap_values, user_inputs)
                    st.session_state.ai_tips = ai_tips
                
                st.success("✅ AI Analysis complete!")
                st.rerun()
        
        with col_btn2:
            if st.button("🔄 Regenerate", use_container_width=True):
                if 'ai_explanation' in st.session_state:
                    del st.session_state.ai_explanation
                if 'ai_tips' in st.session_state:
                    del st.session_state.ai_tips
                st.rerun()
        
        st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
        
        # Show AI explanation if generated
        if 'ai_explanation' in st.session_state and st.session_state.ai_explanation:
            st.markdown(
                """
                <div style="background-color: #1E2433; border-radius: 12px; padding: 1.5rem; 
                            border-left: 4px solid #4A90D9; margin-bottom: 1.5rem;">
                    <h4 style="color: #4A90D9; font-size: 1rem; margin-bottom: 1rem;">
                        📋 Score Summary
                    </h4>
                """,
                unsafe_allow_html=True
            )
            st.markdown(st.session_state.ai_explanation)
            st.markdown("</div>", unsafe_allow_html=True)
        
        # Show default explanation section (always visible)
        render_explanation_section(score, shap_values, user_inputs)


def render_chat_page():
    """Render the AI chat assistant page"""
    
    st.markdown(
        """
        <div style="margin-bottom: 2rem;">
            <h2 style="color: #FFFFFF; font-size: 1.75rem; margin-bottom: 0.5rem;">
                💬 AI Credit Assistant
            </h2>
            <p style="color: #B0B8C4;">
                Ask questions about your credit score and get personalized advice powered by Gemini AI
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Show current score context if available
    if st.session_state.score_calculated and st.session_state.credit_score:
        score = st.session_state.credit_score
        category = Settings.get_score_category(score)
        color = Settings.get_score_color(score)
        
        st.markdown(
            f"""
            <div style="background: linear-gradient(135deg, #1E2433 0%, #252B3B 100%); 
                        border-radius: 12px; padding: 1rem 1.5rem; margin-bottom: 1.5rem;
                        display: flex; align-items: center; border: 1px solid #3A4556;">
                <div style="flex: 1;">
                    <span style="color: #6B7280; font-size: 0.85rem;">Current Score Context</span>
                    <div style="color: #FFFFFF; font-size: 1.1rem; font-weight: 600;">
                        <span style="color: {color}; font-size: 1.5rem;">{score}</span> - {category}
                    </div>
                </div>
                <div style="color: #4A90D9; font-size: 0.9rem;">
                    ✨ AI will personalize responses based on your score
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.info("💡 Calculate your score first for more personalized advice!")
    
    # Render chat section
    render_chat_section()


if __name__ == "__main__":
    main()
