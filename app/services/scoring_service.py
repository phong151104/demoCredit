"""
Credit Scoring Service
Handles credit score calculation (mock implementation - will be replaced with actual ML model)
"""
from typing import Dict, Any, Tuple
import random
from app.config.settings import Settings


class ScoringService:
    """Service for calculating credit scores"""
    
    # Feature weights for mock scoring (will be replaced by ML model)
    FEATURE_WEIGHTS = {
        "on_time_payments": 0.35,
        "credit_utilization": -0.30,
        "credit_history_length": 0.15,
        "num_credit_accounts": 0.05,
        "num_credit_inquiries": -0.05,
        "debt_to_income": -0.10,
        "late_payments_30": -0.15,
        "late_payments_60": -0.20,
        "late_payments_90": -0.25,
        "bankruptcies": -0.30,
        "collections": -0.20,
        "public_records": -0.15,
        "annual_income": 0.05,
        "employment_length": 0.05,
        "total_debt": -0.05,
        "age": 0.02
    }
    
    # Base score
    BASE_SCORE = 670
    
    def __init__(self):
        """Initialize the scoring service"""
        self.model = None  # Placeholder for ML model
    
    def calculate_score(self, user_inputs: Dict[str, Any]) -> Tuple[int, Dict[str, float]]:
        """
        Calculate credit score based on user inputs
        
        Args:
            user_inputs: Dictionary of user input values
            
        Returns:
            Tuple of (credit_score, feature_contributions)
        """
        # Initialize score and contributions
        score = self.BASE_SCORE
        contributions = {}
        
        for feature, weight in self.FEATURE_WEIGHTS.items():
            if feature in user_inputs:
                value = user_inputs[feature]
                contribution = self._calculate_feature_contribution(feature, value, weight)
                contributions[feature] = contribution
                score += contribution
        
        # Ensure score is within FICO range
        score = max(Settings.FICO_MIN, min(Settings.FICO_MAX, int(score)))
        
        return score, contributions
    
    def _calculate_feature_contribution(self, feature: str, value: Any, weight: float) -> float:
        """Calculate the contribution of a single feature to the score"""
        
        # Normalize and calculate contribution based on feature type
        if feature == "on_time_payments":
            # Higher is better (0-100%)
            normalized = (value - 50) / 50  # Center around 50%
            return normalized * weight * 150
        
        elif feature == "credit_utilization":
            # Lower is better (0-100%)
            if value <= 10:
                normalized = 1.0
            elif value <= 30:
                normalized = 0.5
            elif value <= 50:
                normalized = 0
            else:
                normalized = -1.0 * (value - 50) / 50
            return normalized * abs(weight) * -100
        
        elif feature == "credit_history_length":
            # Longer is better (in months)
            if value >= 120:  # 10+ years
                normalized = 1.0
            elif value >= 60:  # 5+ years
                normalized = 0.5
            elif value >= 24:  # 2+ years
                normalized = 0.2
            else:
                normalized = -0.3
            return normalized * weight * 80
        
        elif feature == "num_credit_accounts":
            # Moderate number is best
            if 3 <= value <= 10:
                normalized = 0.5
            elif value > 10:
                normalized = 0.3
            else:
                normalized = -0.2
            return normalized * weight * 40
        
        elif feature == "num_credit_inquiries":
            # Fewer is better
            if value == 0:
                normalized = 0.5
            elif value <= 2:
                normalized = 0
            else:
                normalized = -0.5 * min(value, 10) / 5
            return normalized * abs(weight) * -30
        
        elif feature == "debt_to_income":
            # Lower is better
            if value <= 20:
                normalized = 0.5
            elif value <= 35:
                normalized = 0
            else:
                normalized = -0.5 * min((value - 35), 30) / 30
            return normalized * abs(weight) * -50
        
        elif feature in ["late_payments_30", "late_payments_60", "late_payments_90"]:
            # Fewer is better
            if value == 0:
                normalized = 0.2
            else:
                normalized = -0.5 * min(value, 5)
            return normalized * abs(weight) * -40
        
        elif feature == "bankruptcies":
            # None is best
            if value == 0:
                return 10
            else:
                return -80 * min(value, 3)
        
        elif feature == "collections":
            # None is best
            if value == 0:
                return 5
            else:
                return -30 * min(value, 5)
        
        elif feature == "public_records":
            # None is best
            if value == 0:
                return 5
            else:
                return -25 * min(value, 3)
        
        elif feature == "annual_income":
            # Higher is slightly better
            if value >= 100000:
                return 15
            elif value >= 50000:
                return 5
            else:
                return 0
        
        elif feature == "employment_length":
            # Longer is better
            if value >= 5:
                return 10
            elif value >= 2:
                return 5
            else:
                return 0
        
        elif feature == "total_debt":
            # Context dependent - using ratio approach
            return 0  # Will be factored via debt_to_income
        
        elif feature == "age":
            # Some correlation with credit experience
            if value >= 40:
                return 5
            elif value >= 25:
                return 2
            else:
                return 0
        
        return 0
    
    def predict_score_change(self, current_inputs: Dict[str, Any], 
                            changes: Dict[str, Any]) -> Tuple[int, int]:
        """
        Predict how score would change with proposed changes
        
        Args:
            current_inputs: Current user input values
            changes: Proposed changes to inputs
            
        Returns:
            Tuple of (current_score, projected_score)
        """
        current_score, _ = self.calculate_score(current_inputs)
        
        # Apply changes
        new_inputs = current_inputs.copy()
        new_inputs.update(changes)
        
        new_score, _ = self.calculate_score(new_inputs)
        
        return current_score, new_score
    
    def get_score_factors(self, score: int) -> Dict[str, str]:
        """Get the key factors affecting a score"""
        category = Settings.get_score_category(score)
        
        factors = {
            "category": category,
            "approval_likelihood": self._get_approval_likelihood(score),
            "interest_rate_tier": self._get_interest_tier(score),
            "credit_card_options": self._get_card_options(score),
            "loan_options": self._get_loan_options(score)
        }
        
        return factors
    
    def _get_approval_likelihood(self, score: int) -> str:
        """Get approval likelihood based on score"""
        if score >= 800:
            return "Very High (90%+)"
        elif score >= 740:
            return "High (75-90%)"
        elif score >= 670:
            return "Good (50-75%)"
        elif score >= 580:
            return "Fair (25-50%)"
        else:
            return "Low (<25%)"
    
    def _get_interest_tier(self, score: int) -> str:
        """Get interest rate tier based on score"""
        if score >= 800:
            return "Prime+ (Best Available)"
        elif score >= 740:
            return "Prime"
        elif score >= 670:
            return "Near-Prime"
        elif score >= 580:
            return "Subprime"
        else:
            return "Deep Subprime"
    
    def _get_card_options(self, score: int) -> str:
        """Get credit card options based on score"""
        if score >= 800:
            return "Premium rewards, luxury cards"
        elif score >= 740:
            return "Most rewards cards, good limits"
        elif score >= 670:
            return "Standard cards, moderate limits"
        elif score >= 580:
            return "Secured cards, limited options"
        else:
            return "Secured cards only"
    
    def _get_loan_options(self, score: int) -> str:
        """Get loan options based on score"""
        if score >= 800:
            return "Best rates on all loan types"
        elif score >= 740:
            return "Competitive rates, good terms"
        elif score >= 670:
            return "Standard rates, may need collateral"
        elif score >= 580:
            return "Higher rates, stricter requirements"
        else:
            return "Limited options, very high rates"


# Singleton instance
scoring_service = ScoringService()
