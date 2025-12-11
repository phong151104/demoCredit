"""
SHAP Service for Credit Scoring System
Handles SHAP value calculation and interpretation (mock implementation)
"""
from typing import Dict, Any, List, Tuple
import random
from app.config.settings import Settings


class ShapService:
    """Service for calculating and interpreting SHAP values"""
    
    # Feature display names
    FEATURE_NAMES = {
        "on_time_payments": "On-Time Payments",
        "credit_utilization": "Credit Utilization",
        "credit_history_length": "Credit History Length",
        "num_credit_accounts": "Number of Accounts",
        "num_credit_inquiries": "Credit Inquiries",
        "debt_to_income": "Debt-to-Income Ratio",
        "late_payments_30": "30-Day Late Payments",
        "late_payments_60": "60-Day Late Payments",
        "late_payments_90": "90+ Day Late Payments",
        "bankruptcies": "Bankruptcies",
        "collections": "Collections",
        "public_records": "Public Records",
        "annual_income": "Annual Income",
        "employment_length": "Employment Length",
        "total_debt": "Total Debt",
        "age": "Age"
    }
    
    def __init__(self):
        """Initialize SHAP service"""
        self.explainer = None  # Placeholder for SHAP explainer
    
    def calculate_shap_values(self, user_inputs: Dict[str, Any], 
                              feature_contributions: Dict[str, float]) -> Dict[str, float]:
        """
        Calculate SHAP values for the prediction
        
        Args:
            user_inputs: User input values
            feature_contributions: Feature contributions from scoring service
            
        Returns:
            Dictionary of SHAP values for each feature
        """
        # For now, use feature contributions as mock SHAP values
        # Will be replaced with actual SHAP calculation
        shap_values = {}
        
        for feature, contribution in feature_contributions.items():
            # Add some variation to make it more realistic
            shap_values[feature] = contribution
        
        return shap_values
    
    def get_feature_importance(self, shap_values: Dict[str, float]) -> List[Tuple[str, float, str]]:
        """
        Get sorted feature importance with display names
        
        Args:
            shap_values: Dictionary of SHAP values
            
        Returns:
            List of tuples (display_name, value, direction)
        """
        importance = []
        
        for feature, value in shap_values.items():
            display_name = self.FEATURE_NAMES.get(feature, feature.replace("_", " ").title())
            direction = "positive" if value >= 0 else "negative"
            importance.append((display_name, value, direction))
        
        # Sort by absolute value
        importance.sort(key=lambda x: abs(x[1]), reverse=True)
        
        return importance
    
    def get_top_factors(self, shap_values: Dict[str, float], n: int = 5) -> Dict[str, List]:
        """
        Get top positive and negative factors
        
        Args:
            shap_values: Dictionary of SHAP values
            n: Number of top factors to return
            
        Returns:
            Dictionary with 'positive' and 'negative' factor lists
        """
        sorted_factors = sorted(shap_values.items(), key=lambda x: x[1], reverse=True)
        
        positive = []
        negative = []
        
        for feature, value in sorted_factors:
            display_name = self.FEATURE_NAMES.get(feature, feature.replace("_", " ").title())
            if value > 0:
                positive.append({"feature": display_name, "value": value})
            else:
                negative.append({"feature": display_name, "value": value})
        
        return {
            "positive": positive[:n],
            "negative": negative[:n]
        }
    
    def generate_explanation_text(self, shap_values: Dict[str, float], score: int) -> str:
        """
        Generate a text explanation based on SHAP values
        
        Args:
            shap_values: Dictionary of SHAP values
            score: The predicted credit score
            
        Returns:
            Human-readable explanation string
        """
        factors = self.get_top_factors(shap_values, n=3)
        category = Settings.get_score_category(score)
        
        explanation = f"Your credit score of {score} ({category}) is primarily influenced by:\n\n"
        
        if factors["positive"]:
            explanation += "**Positive factors:**\n"
            for factor in factors["positive"]:
                explanation += f"• {factor['feature']}: Contributing +{factor['value']:.1f} points\n"
        
        if factors["negative"]:
            explanation += "\n**Areas for improvement:**\n"
            for factor in factors["negative"]:
                explanation += f"• {factor['feature']}: Reducing score by {abs(factor['value']):.1f} points\n"
        
        return explanation
    
    def get_improvement_scenarios(self, user_inputs: Dict[str, Any], 
                                  shap_values: Dict[str, float]) -> List[Dict]:
        """
        Generate improvement scenarios based on SHAP analysis
        
        Args:
            user_inputs: Current user inputs
            shap_values: Current SHAP values
            
        Returns:
            List of improvement scenarios
        """
        scenarios = []
        
        # Find negative factors that can be improved
        for feature, value in shap_values.items():
            if value < -5:  # Significant negative impact
                scenario = self._generate_improvement_scenario(feature, user_inputs.get(feature), value)
                if scenario:
                    scenarios.append(scenario)
        
        # Sort by potential impact
        scenarios.sort(key=lambda x: x["potential_improvement"], reverse=True)
        
        return scenarios[:5]
    
    def _generate_improvement_scenario(self, feature: str, current_value: Any, 
                                       shap_value: float) -> Dict:
        """Generate an improvement scenario for a specific feature"""
        
        display_name = self.FEATURE_NAMES.get(feature, feature.replace("_", " ").title())
        
        scenario = {
            "feature": display_name,
            "current_value": current_value,
            "current_impact": shap_value,
            "potential_improvement": 0,
            "recommendation": "",
            "target_value": None,
            "difficulty": "Medium",
            "timeframe": "3-6 months"
        }
        
        if feature == "credit_utilization":
            if current_value > 30:
                target = 25
                scenario["target_value"] = target
                scenario["potential_improvement"] = abs(shap_value) * 0.7
                scenario["recommendation"] = f"Reduce utilization from {current_value}% to {target}%"
                scenario["timeframe"] = "1-2 months"
                scenario["difficulty"] = "Easy"
        
        elif feature == "on_time_payments":
            if current_value < 95:
                target = 100
                scenario["target_value"] = target
                scenario["potential_improvement"] = abs(shap_value) * 0.8
                scenario["recommendation"] = "Make all future payments on time"
                scenario["timeframe"] = "6+ months"
                scenario["difficulty"] = "Medium"
        
        elif feature in ["late_payments_30", "late_payments_60", "late_payments_90"]:
            if current_value > 0:
                scenario["potential_improvement"] = abs(shap_value) * 0.5
                scenario["recommendation"] = "These will age off your report over time. Focus on no new late payments."
                scenario["timeframe"] = "12-24 months"
                scenario["difficulty"] = "Time-dependent"
        
        elif feature == "num_credit_inquiries":
            if current_value > 2:
                scenario["potential_improvement"] = abs(shap_value) * 0.6
                scenario["recommendation"] = "Avoid new credit applications for 6-12 months"
                scenario["timeframe"] = "6-12 months"
                scenario["difficulty"] = "Easy"
        
        elif feature == "debt_to_income":
            if current_value > 30:
                target = 25
                scenario["target_value"] = target
                scenario["potential_improvement"] = abs(shap_value) * 0.7
                scenario["recommendation"] = f"Reduce debt or increase income to lower DTI from {current_value}% to {target}%"
                scenario["timeframe"] = "3-6 months"
                scenario["difficulty"] = "Medium"
        
        return scenario if scenario["potential_improvement"] > 0 else None
    
    def format_shap_for_display(self, shap_values: Dict[str, float]) -> Dict[str, float]:
        """
        Format SHAP values for display with proper names
        
        Args:
            shap_values: Raw SHAP values
            
        Returns:
            SHAP values with display-friendly names
        """
        formatted = {}
        for feature, value in shap_values.items():
            display_name = self.FEATURE_NAMES.get(feature, feature.replace("_", " ").title())
            formatted[display_name] = round(value, 2)
        
        return formatted


# Singleton instance
shap_service = ShapService()
