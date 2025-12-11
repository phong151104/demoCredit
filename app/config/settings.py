"""
Application Settings and Configuration
"""
import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class Settings:
    """Application settings configuration"""
    
    # Application Info
    APP_NAME: str = "Credit Scoring System"
    APP_DESCRIPTION: str = "Advanced Risk Assessment & Prediction Platform"
    VERSION: str = "1.0.0"
    
    # API Keys (loaded from environment)
    GEMINI_API_KEY: Optional[str] = None
    
    # FICO Score Range
    FICO_MIN: int = 300
    FICO_MAX: int = 850
    
    # Score Categories
    SCORE_CATEGORIES = {
        "Exceptional": (800, 850),
        "Very Good": (740, 799),
        "Good": (670, 739),
        "Fair": (580, 669),
        "Poor": (300, 579)
    }
    
    # Score Category Colors
    SCORE_COLORS = {
        "Exceptional": "#00C851",
        "Very Good": "#33B5E5",
        "Good": "#2BBBAD",
        "Fair": "#FFBB33",
        "Poor": "#FF4444"
    }
    
    # Input Fields Configuration
    INPUT_FIELDS = {
        "personal_info": [
            {"name": "age", "label": "Age", "type": "number", "min": 18, "max": 100, "default": 30},
            {"name": "annual_income", "label": "Annual Income ($)", "type": "number", "min": 0, "max": 10000000, "default": 50000},
            {"name": "employment_length", "label": "Employment Length (years)", "type": "number", "min": 0, "max": 50, "default": 5},
        ],
        "credit_history": [
            {"name": "credit_history_length", "label": "Credit History Length (months)", "type": "number", "min": 0, "max": 600, "default": 60},
            {"name": "num_credit_accounts", "label": "Number of Credit Accounts", "type": "number", "min": 0, "max": 50, "default": 5},
            {"name": "num_credit_inquiries", "label": "Credit Inquiries (last 6 months)", "type": "number", "min": 0, "max": 20, "default": 2},
        ],
        "debt_info": [
            {"name": "total_debt", "label": "Total Debt ($)", "type": "number", "min": 0, "max": 10000000, "default": 20000},
            {"name": "credit_utilization", "label": "Credit Utilization (%)", "type": "slider", "min": 0, "max": 100, "default": 30},
            {"name": "debt_to_income", "label": "Debt-to-Income Ratio (%)", "type": "slider", "min": 0, "max": 100, "default": 25},
        ],
        "payment_history": [
            {"name": "on_time_payments", "label": "On-time Payment Rate (%)", "type": "slider", "min": 0, "max": 100, "default": 95},
            {"name": "late_payments_30", "label": "Late Payments (30 days)", "type": "number", "min": 0, "max": 50, "default": 0},
            {"name": "late_payments_60", "label": "Late Payments (60 days)", "type": "number", "min": 0, "max": 50, "default": 0},
            {"name": "late_payments_90", "label": "Late Payments (90+ days)", "type": "number", "min": 0, "max": 50, "default": 0},
        ],
        "other_factors": [
            {"name": "bankruptcies", "label": "Bankruptcies", "type": "number", "min": 0, "max": 10, "default": 0},
            {"name": "collections", "label": "Accounts in Collections", "type": "number", "min": 0, "max": 20, "default": 0},
            {"name": "public_records", "label": "Public Records", "type": "number", "min": 0, "max": 10, "default": 0},
        ]
    }
    
    def __post_init__(self):
        """Load environment variables after initialization"""
        self.GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", self.GEMINI_API_KEY)
    
    @classmethod
    def get_score_category(cls, score: int) -> str:
        """Get the category name for a given score"""
        for category, (min_score, max_score) in cls.SCORE_CATEGORIES.items():
            if min_score <= score <= max_score:
                return category
        return "Unknown"
    
    @classmethod
    def get_score_color(cls, score: int) -> str:
        """Get the color for a given score"""
        category = cls.get_score_category(score)
        return cls.SCORE_COLORS.get(category, "#FFFFFF")


# Global settings instance
settings = Settings()
