"""
Score Display Component for Credit Scoring System
"""
import streamlit as st
from app.config.settings import Settings
from app.config.theme import ThemeConfig


def render_score_display(score: int):
    """Render the credit score display with gauge and details"""
    category = Settings.get_score_category(score)
    color = Settings.get_score_color(score)
    
    # Calculate progress percentage
    progress = (score - Settings.FICO_MIN) / (Settings.FICO_MAX - Settings.FICO_MIN) * 100
    
    # Container with simple styling
    st.markdown(
        f"""
        <div style="background: linear-gradient(135deg, #1A1F2E 0%, #252B3B 100%); 
                    border-radius: 20px; padding: 2.5rem; text-align: center; 
                    border: 1px solid #3A4556; box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);">
            <div style="margin-bottom: 1rem;">
                <span style="color: #B0B8C4; font-size: 0.9rem; text-transform: uppercase; 
                             letter-spacing: 1px;">YOUR CREDIT SCORE</span>
            </div>
            <div style="font-size: 5rem; font-weight: 800; line-height: 1; 
                        margin-bottom: 0.5rem; color: {color}; 
                        text-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);">{score}</div>
            <div style="font-size: 1.5rem; font-weight: 600; margin-bottom: 0.5rem; color: {color};">{category}</div>
            <div style="color: #6B7280; font-size: 0.9rem;">FICO Score Range: {Settings.FICO_MIN} - {Settings.FICO_MAX}</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Progress bar
    st.markdown(
        f"""
        <div style="background-color: #252B3B; border-radius: 10px; height: 12px; 
                    margin-top: 1.5rem; overflow: hidden;">
            <div style="height: 100%; width: {progress}%; border-radius: 10px; 
                        background: linear-gradient(90deg, #FF4444 0%, #FFBB33 30%, #2BBBAD 60%, #00C851 100%);"></div>
        </div>
        <div style="display: flex; justify-content: space-between; margin-top: 0.5rem;">
            <span style="color: #6B7280; font-size: 0.7rem;">Poor</span>
            <span style="color: #6B7280; font-size: 0.7rem;">Fair</span>
            <span style="color: #6B7280; font-size: 0.7rem;">Good</span>
            <span style="color: #6B7280; font-size: 0.7rem;">Very Good</span>
            <span style="color: #6B7280; font-size: 0.7rem;">Exceptional</span>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
    
    # Score breakdown metrics - 2x2 grid for better display
    col1, col2 = st.columns(2)
    
    with col1:
        render_metric_card("Category", category, color)
        st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
        approval_chance = calculate_approval_chance(score)
        render_metric_card("Approval Odds", approval_chance, ThemeConfig.ACCENT_INFO)
    
    with col2:
        percentile = calculate_percentile(score)
        render_metric_card("Percentile", f"{percentile}%", ThemeConfig.PRIMARY_COLOR)
        st.markdown("<div style='height: 0.5rem;'></div>", unsafe_allow_html=True)
        interest_impact = get_interest_impact(score)
        render_metric_card("Rate Impact", interest_impact, ThemeConfig.ACCENT_WARNING)


def render_metric_card(label: str, value: str, color: str):
    """Render a single metric card"""
    st.markdown(
        f"""
        <div style="background-color: #1E2433; border: 1px solid #3A4556; 
                    border-radius: 12px; padding: 1.25rem; text-align: center;">
            <div style="font-size: 1.75rem; font-weight: 700; color: {color}; margin-bottom: 0.5rem;">{value}</div>
            <div style="font-size: 0.8rem; color: #B0B8C4;">{label}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_score_gauge(score: int):
    """Render a circular gauge for the score (alternative display)"""
    color = Settings.get_score_color(score)
    category = Settings.get_score_category(score)
    
    # Calculate angle for gauge
    percentage = (score - Settings.FICO_MIN) / (Settings.FICO_MAX - Settings.FICO_MIN)
    angle = percentage * 180  # Semi-circle
    
    st.markdown(
        f"""
        <div style="text-align: center; padding: 2rem;">
            <svg width="250" height="150" viewBox="0 0 250 150">
                <!-- Background arc -->
                <path d="M 25 125 A 100 100 0 0 1 225 125" 
                      fill="none" stroke="#3A4556" stroke-width="20" stroke-linecap="round"/>
                <!-- Score arc -->
                <path d="M 25 125 A 100 100 0 0 1 225 125" 
                      fill="none" stroke="url(#scoreGradient)" stroke-width="20" 
                      stroke-linecap="round" stroke-dasharray="{percentage * 314} 314"/>
                <!-- Gradient definition -->
                <defs>
                    <linearGradient id="scoreGradient" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" style="stop-color:#FF4444"/>
                        <stop offset="50%" style="stop-color:#FFBB33"/>
                        <stop offset="100%" style="stop-color:#00C851"/>
                    </linearGradient>
                </defs>
                <!-- Score text -->
                <text x="125" y="100" text-anchor="middle" font-size="48" font-weight="bold" fill="{color}">
                    {score}
                </text>
                <text x="125" y="130" text-anchor="middle" font-size="16" fill="#B0B8C4">
                    {category}
                </text>
            </svg>
        </div>
        """,
        unsafe_allow_html=True
    )


def calculate_percentile(score: int) -> int:
    """Calculate approximate percentile based on score (mock calculation)"""
    if score >= 800:
        return 95 + min(4, (score - 800) // 10)
    elif score >= 740:
        return 75 + (score - 740) // 4
    elif score >= 670:
        return 40 + (score - 670) // 2
    elif score >= 580:
        return 15 + (score - 580) // 4
    else:
        return max(1, (score - 300) // 20)


def calculate_approval_chance(score: int) -> str:
    """Calculate approval chance based on score"""
    if score >= 800:
        return "Very High"
    elif score >= 740:
        return "High"
    elif score >= 670:
        return "Good"
    elif score >= 580:
        return "Fair"
    else:
        return "Low"


def get_interest_impact(score: int) -> str:
    """Get interest rate impact based on score"""
    if score >= 800:
        return "Best Rates"
    elif score >= 740:
        return "Low Rates"
    elif score >= 670:
        return "Avg Rates"
    elif score >= 580:
        return "High Rates"
    else:
        return "Very High"
