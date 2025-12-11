"""
Input Form Component for Credit Scoring System
"""
import streamlit as st
from typing import Dict, Any
from app.config.settings import Settings
from app.components.header import render_card_header


def render_input_form() -> Dict[str, Any]:
    """Render the input form for credit scoring and return the collected data"""
    
    user_inputs = {}
    
    # Personal Information Section
    with st.expander("👤 Personal Information", expanded=True):
        cols = st.columns(3)
        for idx, field in enumerate(Settings.INPUT_FIELDS["personal_info"]):
            with cols[idx % 3]:
                user_inputs[field["name"]] = render_field(field)
    
    # Credit History Section
    with st.expander("📋 Credit History", expanded=True):
        cols = st.columns(3)
        for idx, field in enumerate(Settings.INPUT_FIELDS["credit_history"]):
            with cols[idx % 3]:
                user_inputs[field["name"]] = render_field(field)
    
    # Debt Information Section
    with st.expander("💰 Debt Information", expanded=True):
        cols = st.columns(3)
        for idx, field in enumerate(Settings.INPUT_FIELDS["debt_info"]):
            with cols[idx % 3]:
                user_inputs[field["name"]] = render_field(field)
    
    # Payment History Section
    with st.expander("📅 Payment History", expanded=True):
        cols = st.columns(4)
        for idx, field in enumerate(Settings.INPUT_FIELDS["payment_history"]):
            with cols[idx % 4]:
                user_inputs[field["name"]] = render_field(field)
    
    # Other Factors Section
    with st.expander("⚠️ Other Factors", expanded=True):
        cols = st.columns(3)
        for idx, field in enumerate(Settings.INPUT_FIELDS["other_factors"]):
            with cols[idx % 3]:
                user_inputs[field["name"]] = render_field(field)
    
    return user_inputs


def render_field(field: Dict[str, Any]) -> Any:
    """Render a single input field based on its type"""
    field_type = field.get("type", "number")
    
    if field_type == "number":
        return st.number_input(
            label=field["label"],
            min_value=field.get("min", 0),
            max_value=field.get("max", 1000000),
            value=field.get("default", 0),
            step=1,
            key=f"input_{field['name']}"
        )
    
    elif field_type == "slider":
        return st.slider(
            label=field["label"],
            min_value=field.get("min", 0),
            max_value=field.get("max", 100),
            value=field.get("default", 50),
            key=f"input_{field['name']}"
        )
    
    elif field_type == "select":
        return st.selectbox(
            label=field["label"],
            options=field.get("options", []),
            index=field.get("default_index", 0),
            key=f"input_{field['name']}"
        )
    
    elif field_type == "text":
        return st.text_input(
            label=field["label"],
            value=field.get("default", ""),
            key=f"input_{field['name']}"
        )
    
    return None


def render_quick_form() -> Dict[str, Any]:
    """Render a simplified quick input form"""
    st.markdown(
        """
        <div class="custom-card">
            <h3>🚀 Quick Assessment</h3>
            <p style="color: #B0B8C4; font-size: 0.9rem;">
                Enter key information for a quick credit score estimate
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    quick_inputs = {}
    
    col1, col2 = st.columns(2)
    
    with col1:
        quick_inputs["annual_income"] = st.number_input(
            "💵 Annual Income ($)",
            min_value=0,
            max_value=10000000,
            value=50000,
            step=1000
        )
        
        quick_inputs["credit_utilization"] = st.slider(
            "📊 Credit Utilization (%)",
            min_value=0,
            max_value=100,
            value=30
        )
        
        quick_inputs["num_credit_accounts"] = st.number_input(
            "💳 Number of Credit Accounts",
            min_value=0,
            max_value=50,
            value=5
        )
    
    with col2:
        quick_inputs["on_time_payments"] = st.slider(
            "✅ On-time Payment Rate (%)",
            min_value=0,
            max_value=100,
            value=95
        )
        
        quick_inputs["credit_history_length"] = st.number_input(
            "📅 Credit History (months)",
            min_value=0,
            max_value=600,
            value=60
        )
        
        quick_inputs["total_debt"] = st.number_input(
            "💰 Total Debt ($)",
            min_value=0,
            max_value=10000000,
            value=20000,
            step=1000
        )
    
    return quick_inputs


def validate_inputs(inputs: Dict[str, Any]) -> tuple[bool, list]:
    """Validate user inputs and return validation status and errors"""
    errors = []
    
    # Age validation
    if "age" in inputs:
        if inputs["age"] < 18:
            errors.append("Age must be at least 18 years old")
    
    # Income validation
    if "annual_income" in inputs:
        if inputs["annual_income"] < 0:
            errors.append("Annual income cannot be negative")
    
    # Credit utilization validation
    if "credit_utilization" in inputs:
        if inputs["credit_utilization"] > 100:
            errors.append("Credit utilization cannot exceed 100%")
    
    # Payment rate validation
    if "on_time_payments" in inputs:
        if inputs["on_time_payments"] > 100:
            errors.append("On-time payment rate cannot exceed 100%")
    
    return len(errors) == 0, errors
