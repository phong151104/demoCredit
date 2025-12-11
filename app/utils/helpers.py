"""
Helper Functions for Credit Scoring System
"""
from typing import Dict, Any, List
from datetime import datetime
import json


def format_currency(value: float) -> str:
    """Format a number as currency"""
    return f"${value:,.2f}"


def format_percentage(value: float) -> str:
    """Format a number as percentage"""
    return f"{value:.1f}%"


def format_number(value: float, decimals: int = 0) -> str:
    """Format a number with thousand separators"""
    if decimals == 0:
        return f"{int(value):,}"
    return f"{value:,.{decimals}f}"


def get_score_color_gradient(score: int, min_score: int = 300, max_score: int = 850) -> str:
    """
    Get a color for a score on a gradient from red to green
    
    Args:
        score: The credit score
        min_score: Minimum possible score
        max_score: Maximum possible score
        
    Returns:
        Hex color string
    """
    # Normalize score to 0-1 range
    normalized = (score - min_score) / (max_score - min_score)
    normalized = max(0, min(1, normalized))
    
    # Color gradient: Red (poor) -> Yellow (fair) -> Green (excellent)
    if normalized < 0.5:
        # Red to Yellow
        r = 255
        g = int(255 * (normalized * 2))
        b = 0
    else:
        # Yellow to Green
        r = int(255 * (1 - (normalized - 0.5) * 2))
        g = 255
        b = 0
    
    return f"#{r:02x}{g:02x}{b:02x}"


def calculate_score_change(old_score: int, new_score: int) -> Dict[str, Any]:
    """
    Calculate the change between two scores
    
    Args:
        old_score: Previous score
        new_score: Current score
        
    Returns:
        Dictionary with change information
    """
    change = new_score - old_score
    percentage_change = (change / old_score * 100) if old_score > 0 else 0
    
    return {
        "old_score": old_score,
        "new_score": new_score,
        "change": change,
        "percentage_change": percentage_change,
        "direction": "up" if change > 0 else "down" if change < 0 else "unchanged",
        "is_positive": change > 0
    }


def get_score_insights(score: int) -> List[Dict[str, str]]:
    """
    Get insights based on credit score
    
    Args:
        score: The credit score
        
    Returns:
        List of insight dictionaries
    """
    insights = []
    
    if score >= 800:
        insights.append({
            "type": "success",
            "title": "Exceptional Credit",
            "message": "You're in the top tier! Lenders will compete for your business."
        })
        insights.append({
            "type": "info",
            "title": "Best Rates Available",
            "message": "You qualify for the lowest interest rates on all credit products."
        })
    elif score >= 740:
        insights.append({
            "type": "success",
            "title": "Very Good Credit",
            "message": "You have access to favorable rates and terms."
        })
        insights.append({
            "type": "info",
            "title": "Near Exceptional",
            "message": "A small improvement could push you into the exceptional range."
        })
    elif score >= 670:
        insights.append({
            "type": "info",
            "title": "Good Credit",
            "message": "You qualify for most credit products with competitive rates."
        })
        insights.append({
            "type": "tip",
            "title": "Room for Growth",
            "message": "Focus on payment history and utilization to improve."
        })
    elif score >= 580:
        insights.append({
            "type": "warning",
            "title": "Fair Credit",
            "message": "You may face higher interest rates and stricter terms."
        })
        insights.append({
            "type": "tip",
            "title": "Building Opportunity",
            "message": "Consistent on-time payments will help rebuild your score."
        })
    else:
        insights.append({
            "type": "alert",
            "title": "Credit Needs Work",
            "message": "You may have difficulty getting approved for credit products."
        })
        insights.append({
            "type": "tip",
            "title": "Start Fresh",
            "message": "Consider a secured credit card to begin rebuilding."
        })
    
    return insights


def export_report(score: int, shap_values: Dict[str, float], 
                  user_inputs: Dict[str, Any], tips: List[Dict]) -> Dict[str, Any]:
    """
    Export a complete credit report as a dictionary
    
    Args:
        score: The credit score
        shap_values: SHAP values for features
        user_inputs: User input values
        tips: Improvement tips
        
    Returns:
        Complete report dictionary
    """
    from app.config.settings import Settings
    
    report = {
        "generated_at": datetime.now().isoformat(),
        "summary": {
            "score": score,
            "category": Settings.get_score_category(score),
            "percentile": calculate_percentile(score)
        },
        "factors": {
            "positive": {k: v for k, v in shap_values.items() if v > 0},
            "negative": {k: v for k, v in shap_values.items() if v < 0}
        },
        "user_profile": user_inputs,
        "recommendations": tips,
        "insights": get_score_insights(score)
    }
    
    return report


def calculate_percentile(score: int) -> int:
    """Calculate approximate percentile for a score"""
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


def format_feature_name(feature: str) -> str:
    """Format a feature name for display"""
    return feature.replace("_", " ").title()


def get_timestamp() -> str:
    """Get current timestamp as formatted string"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
