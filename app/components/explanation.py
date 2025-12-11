"""
Explanation Section Component for Credit Scoring System
AI-powered explanations and improvement suggestions
"""
import streamlit as st
from typing import Dict, List
from app.config.settings import Settings


def render_explanation_section(score: int, shap_values: Dict[str, float], user_inputs: Dict):
    """Render the AI explanation section with improvement tips"""
    
    st.markdown(
        """
        <div class="custom-card">
            <h3 style="color: #FFFFFF; font-size: 1.25rem; margin-bottom: 0.5rem;">
                🤖 AI-Powered Analysis
            </h3>
            <p style="color: #B0B8C4; font-size: 0.85rem;">
                Personalized insights and recommendations powered by Gemini AI
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Generate explanation
    explanation = generate_score_explanation(score, shap_values, user_inputs)
    
    # Display explanation
    st.markdown(
        f"""
        <div style="background-color: #1E2433; border-radius: 12px; padding: 1.5rem; 
                    border-left: 4px solid #4A90D9; margin-bottom: 1.5rem;">
            <h4 style="color: #4A90D9; font-size: 1rem; margin-bottom: 1rem;">
                📋 Score Summary
            </h4>
            <p style="color: #FFFFFF; font-size: 0.95rem; line-height: 1.7;">
                {explanation}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Improvement suggestions
    st.markdown("### 💡 Personalized Improvement Tips")
    
    tips = generate_improvement_tips(score, shap_values, user_inputs)
    
    for i, tip in enumerate(tips):
        impact_class = tip["impact"].lower()
        impact_color = {
            "high": "#00C851",
            "medium": "#FFBB33",
            "low": "#33B5E5"
        }.get(impact_class, "#4A90D9")
        
        st.markdown(
            f"""
            <div class="improvement-tip {impact_class}-impact" style="border-left-color: {impact_color};">
                <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 0.5rem;">
                    <h4 style="color: #FFFFFF; font-size: 1rem; margin: 0;">
                        {tip['icon']} {tip['title']}
                    </h4>
                    <span style="background-color: {impact_color}; color: #000; padding: 0.25rem 0.75rem; 
                                 border-radius: 12px; font-size: 0.75rem; font-weight: 600;">
                        {tip['impact']} Impact
                    </span>
                </div>
                <p style="color: #B0B8C4; font-size: 0.9rem; margin: 0; line-height: 1.6;">
                    {tip['description']}
                </p>
                <div style="margin-top: 0.75rem;">
                    <span style="color: #4A90D9; font-size: 0.85rem;">
                        ⏱️ Timeline: {tip['timeline']}
                    </span>
                    <span style="color: {impact_color}; font-size: 0.85rem; margin-left: 1rem;">
                        📈 Potential: +{tip['potential_points']} points
                    </span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    # Action plan
    st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)
    render_action_plan(score, tips)


def generate_score_explanation(score: int, shap_values: Dict[str, float], user_inputs: Dict) -> str:
    """Generate a natural language explanation of the score (mock - will use Gemini)"""
    
    category = Settings.get_score_category(score)
    
    # Find top positive and negative factors
    sorted_factors = sorted(shap_values.items(), key=lambda x: x[1], reverse=True)
    top_positive = [f for f in sorted_factors if f[1] > 0][:2]
    top_negative = [f for f in sorted_factors if f[1] < 0][:2]
    
    explanation = f"Your credit score of <strong>{score}</strong> falls in the <strong>{category}</strong> category. "
    
    if top_positive:
        factors = " and ".join([f[0].replace("_", " ").title() for f in top_positive])
        explanation += f"Your score benefits from your strong <strong>{factors}</strong>. "
    
    if top_negative:
        factors = " and ".join([f[0].replace("_", " ").title() for f in top_negative])
        explanation += f"However, <strong>{factors}</strong> are currently limiting your score. "
    
    if score >= 740:
        explanation += "You're in excellent shape for most credit products and will likely qualify for the best rates available."
    elif score >= 670:
        explanation += "You have a solid foundation and with some focused improvements, you can reach the excellent tier."
    elif score >= 580:
        explanation += "There's room for improvement, but you're on the right track. Focus on the recommendations below to boost your score."
    else:
        explanation += "Don't worry - with consistent effort on the key areas below, you can significantly improve your score over time."
    
    return explanation


def generate_improvement_tips(score: int, shap_values: Dict[str, float], user_inputs: Dict) -> List[Dict]:
    """Generate personalized improvement tips based on the analysis (mock - will use Gemini)"""
    
    tips = []
    
    # Check credit utilization
    if user_inputs.get("credit_utilization", 30) > 30:
        tips.append({
            "icon": "💳",
            "title": "Lower Credit Utilization",
            "description": f"Your current utilization is {user_inputs.get('credit_utilization', 30)}%. "
                          "Aim to keep it below 30%, ideally under 10%. Consider paying down balances or requesting credit limit increases.",
            "impact": "High",
            "timeline": "1-2 months",
            "potential_points": 30
        })
    
    # Check payment history
    if user_inputs.get("on_time_payments", 95) < 95:
        tips.append({
            "icon": "📅",
            "title": "Improve Payment History",
            "description": "Your on-time payment rate could be better. Set up automatic payments to ensure you never miss a due date. "
                          "Payment history is the most important factor in your score.",
            "impact": "High",
            "timeline": "3-6 months",
            "potential_points": 50
        })
    
    # Check for late payments
    total_late = user_inputs.get("late_payments_30", 0) + user_inputs.get("late_payments_60", 0) + user_inputs.get("late_payments_90", 0)
    if total_late > 0:
        tips.append({
            "icon": "⚠️",
            "title": "Address Late Payments",
            "description": f"You have {total_late} late payment(s) on record. While you can't remove accurate late payments, "
                          "you can focus on making all future payments on time. Consider setting up autopay.",
            "impact": "High",
            "timeline": "Ongoing",
            "potential_points": 40
        })
    
    # Check credit history length
    if user_inputs.get("credit_history_length", 60) < 36:
        tips.append({
            "icon": "📆",
            "title": "Build Credit History",
            "description": "Your credit history is relatively short. Keep your oldest accounts open and active. "
                          "Consider becoming an authorized user on a family member's long-standing account.",
            "impact": "Medium",
            "timeline": "6-12 months",
            "potential_points": 20
        })
    
    # Check credit inquiries
    if user_inputs.get("num_credit_inquiries", 2) > 3:
        tips.append({
            "icon": "🔍",
            "title": "Limit Credit Inquiries",
            "description": f"You have {user_inputs.get('num_credit_inquiries', 2)} recent inquiries. "
                          "Avoid applying for new credit unless necessary. Inquiries impact your score for up to 12 months.",
            "impact": "Low",
            "timeline": "6-12 months",
            "potential_points": 10
        })
    
    # Check debt-to-income
    if user_inputs.get("debt_to_income", 25) > 35:
        tips.append({
            "icon": "💰",
            "title": "Reduce Debt-to-Income Ratio",
            "description": "Your debt-to-income ratio is high. Focus on paying down debt or increasing income. "
                          "This improves both your score and loan approval chances.",
            "impact": "Medium",
            "timeline": "3-6 months",
            "potential_points": 25
        })
    
    # Check for collections/bankruptcies
    if user_inputs.get("collections", 0) > 0 or user_inputs.get("bankruptcies", 0) > 0:
        tips.append({
            "icon": "🏛️",
            "title": "Address Negative Items",
            "description": "You have collections or public records on file. Consider negotiating pay-for-delete agreements "
                          "with collection agencies. These items have less impact as they age.",
            "impact": "High",
            "timeline": "Varies",
            "potential_points": 60
        })
    
    # General tips if score is already good
    if score >= 740 and len(tips) < 2:
        tips.append({
            "icon": "🌟",
            "title": "Maintain Excellence",
            "description": "You're doing great! Continue your current habits. Monitor your credit regularly and "
                          "keep credit utilization low to maintain your excellent score.",
            "impact": "Low",
            "timeline": "Ongoing",
            "potential_points": 5
        })
    
    # Credit mix tip
    if user_inputs.get("num_credit_accounts", 5) < 3:
        tips.append({
            "icon": "🎯",
            "title": "Diversify Credit Mix",
            "description": "Consider having a healthy mix of credit types (credit cards, installment loans). "
                          "This shows lenders you can manage different types of credit responsibly.",
            "impact": "Low",
            "timeline": "3-6 months",
            "potential_points": 15
        })
    
    # Sort by impact
    impact_order = {"High": 0, "Medium": 1, "Low": 2}
    tips.sort(key=lambda x: impact_order.get(x["impact"], 3))
    
    return tips[:5]  # Return top 5 tips


def render_action_plan(score: int, tips: List[Dict]):
    """Render a prioritized action plan"""
    
    st.markdown(
        """
        <div class="custom-card">
            <h3 style="color: #FFFFFF; font-size: 1.1rem; margin-bottom: 1rem;">
                📋 Your 90-Day Action Plan
            </h3>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    # Calculate potential improvement
    total_potential = sum(tip["potential_points"] for tip in tips)
    projected_score = min(850, score + total_potential)
    projected_category = Settings.get_score_category(projected_score)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(
            f"""
            <div style="background-color: #1E2433; border-radius: 12px; padding: 1.25rem; text-align: center;">
                <div style="color: #6B7280; font-size: 0.85rem; margin-bottom: 0.5rem;">Current Score</div>
                <div style="color: #FFFFFF; font-size: 2rem; font-weight: 700;">{score}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col2:
        st.markdown(
            """
            <div style="display: flex; align-items: center; justify-content: center; height: 100%;">
                <div style="font-size: 2rem; color: #4A90D9;">→</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    with col3:
        st.markdown(
            f"""
            <div style="background: linear-gradient(135deg, #2C5282 0%, #6B8DD6 100%); 
                        border-radius: 12px; padding: 1.25rem; text-align: center;">
                <div style="color: rgba(255,255,255,0.8); font-size: 0.85rem; margin-bottom: 0.5rem;">Potential Score</div>
                <div style="color: #FFFFFF; font-size: 2rem; font-weight: 700;">{projected_score}</div>
                <div style="color: rgba(255,255,255,0.7); font-size: 0.8rem;">{projected_category}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    
    # Timeline
    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)
    
    st.markdown(
        f"""
        <div style="background-color: #252B3B; border-radius: 8px; padding: 1rem; text-align: center;">
            <span style="color: #B0B8C4; font-size: 0.9rem;">
                By following these tips, you could potentially improve by 
                <strong style="color: #00C851;">+{total_potential} points</strong> 
                within 90 days
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )
