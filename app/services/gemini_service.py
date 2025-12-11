"""
Gemini AI Service for Credit Scoring System
Handles AI-powered explanations and chat functionality
"""
import os
from typing import Dict, Any, List, Optional
from app.config.settings import Settings


class GeminiService:
    """Service for Gemini AI integration"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Gemini service
        
        Args:
            api_key: Gemini API key (optional, will use env variable if not provided)
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.model = None
        self._initialized = False
        
        # System prompt for credit scoring context
        self.system_prompt = """You are an expert AI Credit Score Advisor integrated into a Credit Scoring System. 
Your role is to:
1. Explain credit scores and their components in simple, understandable terms
2. Provide personalized advice based on the user's specific credit profile
3. Suggest actionable steps to improve credit scores
4. Answer questions about credit, loans, and financial health
5. Interpret SHAP values and explain how different factors affect the score

Always be:
- Helpful and encouraging, even for low scores
- Accurate with financial information
- Clear about what factors have the most impact
- Specific with recommendations
- Professional but friendly

Remember: You're helping real people understand and improve their financial health."""

    def initialize(self) -> bool:
        """
        Initialize the Gemini model
        
        Returns:
            True if initialization successful, False otherwise
        """
        if not self.api_key:
            print("Warning: Gemini API key not found. Using mock responses.")
            return False
        
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-2.5-flash')
            self._initialized = True
            return True
        except ImportError:
            print("Warning: google-generativeai package not installed.")
            return False
        except Exception as e:
            print(f"Error initializing Gemini: {e}")
            return False
    
    def generate_score_explanation(self, score: int, shap_values: Dict[str, float], 
                                   user_inputs: Dict[str, Any]) -> str:
        """
        Generate a detailed explanation of the credit score
        
        Args:
            score: The credit score
            shap_values: SHAP values for each feature
            user_inputs: User input values
            
        Returns:
            AI-generated explanation
        """
        if self._initialized and self.model:
            try:
                prompt = self._build_explanation_prompt(score, shap_values, user_inputs)
                response = self.model.generate_content(prompt)
                return response.text
            except Exception as e:
                print(f"Error generating explanation: {e}")
                return self._generate_mock_explanation(score, shap_values, user_inputs)
        else:
            return self._generate_mock_explanation(score, shap_values, user_inputs)
    
    def generate_improvement_tips(self, score: int, shap_values: Dict[str, float], 
                                  user_inputs: Dict[str, Any]) -> List[Dict]:
        """
        Generate personalized improvement tips
        
        Args:
            score: The credit score
            shap_values: SHAP values for each feature
            user_inputs: User input values
            
        Returns:
            List of improvement tips
        """
        if self._initialized and self.model:
            try:
                prompt = self._build_tips_prompt(score, shap_values, user_inputs)
                response = self.model.generate_content(prompt)
                return self._parse_tips_response(response.text)
            except Exception as e:
                print(f"Error generating tips: {e}")
                return self._generate_mock_tips(score, shap_values, user_inputs)
        else:
            return self._generate_mock_tips(score, shap_values, user_inputs)
    
    def chat(self, message: str, context: Dict[str, Any] = None) -> str:
        """
        Handle chat messages with context
        
        Args:
            message: User's chat message
            context: Optional context (score, shap values, etc.)
            
        Returns:
            AI response
        """
        if self._initialized and self.model:
            try:
                prompt = self._build_chat_prompt(message, context)
                response = self.model.generate_content(prompt)
                return response.text
            except Exception as e:
                print(f"Error in chat: {e}")
                return self._generate_mock_chat_response(message, context)
        else:
            return self._generate_mock_chat_response(message, context)
    
    def _build_explanation_prompt(self, score: int, shap_values: Dict[str, float], 
                                  user_inputs: Dict[str, Any]) -> str:
        """Build prompt for score explanation"""
        
        category = Settings.get_score_category(score)
        
        # Sort SHAP values
        positive_factors = {k: v for k, v in shap_values.items() if v > 0}
        negative_factors = {k: v for k, v in shap_values.items() if v < 0}
        
        prompt = f"""{self.system_prompt}

Please provide a clear, personalized explanation of this credit score:

CREDIT SCORE: {score} ({category})

POSITIVE FACTORS (helping the score):
{self._format_factors(positive_factors)}

NEGATIVE FACTORS (hurting the score):
{self._format_factors(negative_factors)}

USER PROFILE:
- Annual Income: ${user_inputs.get('annual_income', 'N/A'):,}
- Credit Utilization: {user_inputs.get('credit_utilization', 'N/A')}%
- On-Time Payments: {user_inputs.get('on_time_payments', 'N/A')}%
- Credit History: {user_inputs.get('credit_history_length', 'N/A')} months

Provide a 2-3 paragraph explanation that:
1. Summarizes their overall credit health
2. Highlights the main factors affecting their score
3. Gives an encouraging but realistic assessment

Keep it conversational and easy to understand."""
        
        return prompt
    
    def _build_tips_prompt(self, score: int, shap_values: Dict[str, float], 
                           user_inputs: Dict[str, Any]) -> str:
        """Build prompt for improvement tips"""
        
        negative_factors = {k: v for k, v in sorted(shap_values.items(), key=lambda x: x[1])[:5]}
        
        prompt = f"""{self.system_prompt}

Generate 3-5 specific, actionable tips to improve this credit score:

CURRENT SCORE: {score}
TARGET: {min(850, score + 50)} (within 6 months)

BIGGEST AREAS FOR IMPROVEMENT:
{self._format_factors(negative_factors)}

CURRENT VALUES:
- Credit Utilization: {user_inputs.get('credit_utilization', 30)}%
- On-Time Payments: {user_inputs.get('on_time_payments', 95)}%
- Credit Inquiries: {user_inputs.get('num_credit_inquiries', 2)}
- Debt-to-Income: {user_inputs.get('debt_to_income', 25)}%

For each tip, provide:
1. A clear title
2. Specific action to take
3. Expected impact (High/Medium/Low)
4. Timeframe for results
5. Estimated point improvement

Format as a structured list."""
        
        return prompt
    
    def _build_chat_prompt(self, message: str, context: Dict[str, Any] = None) -> str:
        """Build prompt for chat interaction"""
        
        context_str = ""
        if context:
            score = context.get("score", "Unknown")
            category = context.get("category", "Unknown")
            context_str = f"\n\nUSER'S CREDIT CONTEXT:\n- Current Score: {score} ({category})"
        
        prompt = f"""{self.system_prompt}
{context_str}

USER MESSAGE: {message}

Provide a helpful, accurate, and encouraging response. Be specific when possible."""
        
        return prompt
    
    def _format_factors(self, factors: Dict[str, float]) -> str:
        """Format factors for prompt"""
        if not factors:
            return "None"
        
        lines = []
        for feature, value in sorted(factors.items(), key=lambda x: abs(x[1]), reverse=True):
            display_name = feature.replace("_", " ").title()
            sign = "+" if value >= 0 else ""
            lines.append(f"- {display_name}: {sign}{value:.1f} points")
        
        return "\n".join(lines)
    
    def _generate_mock_explanation(self, score: int, shap_values: Dict[str, float], 
                                   user_inputs: Dict[str, Any]) -> str:
        """Generate mock explanation when API is not available"""
        
        category = Settings.get_score_category(score)
        
        positive = [k for k, v in shap_values.items() if v > 5]
        negative = [k for k, v in shap_values.items() if v < -5]
        
        explanation = f"Your credit score of {score} places you in the **{category}** category. "
        
        if positive:
            pos_names = [p.replace("_", " ").title() for p in positive[:2]]
            explanation += f"Your score benefits from your strong {' and '.join(pos_names)}. "
        
        if negative:
            neg_names = [n.replace("_", " ").title() for n in negative[:2]]
            explanation += f"Areas that could use improvement include your {' and '.join(neg_names)}. "
        
        if score >= 740:
            explanation += "Overall, you're in excellent shape and should qualify for the best rates on most credit products."
        elif score >= 670:
            explanation += "You have a solid credit foundation. With some focused improvements, you could move into the excellent range."
        else:
            explanation += "There's room for improvement, but don't be discouraged. With consistent effort, you can significantly boost your score."
        
        return explanation
    
    def _generate_mock_tips(self, score: int, shap_values: Dict[str, float], 
                            user_inputs: Dict[str, Any]) -> List[Dict]:
        """Generate mock tips when API is not available"""
        
        tips = []
        
        # Check utilization
        util = user_inputs.get("credit_utilization", 30)
        if util > 30:
            tips.append({
                "title": "Lower Credit Utilization",
                "action": f"Reduce your utilization from {util}% to below 30%",
                "impact": "High",
                "timeframe": "1-2 months",
                "points": "20-30"
            })
        
        # Check payment history
        payments = user_inputs.get("on_time_payments", 95)
        if payments < 95:
            tips.append({
                "title": "Improve Payment History",
                "action": "Set up automatic payments to never miss a due date",
                "impact": "High",
                "timeframe": "3-6 months",
                "points": "30-50"
            })
        
        # Check inquiries
        inquiries = user_inputs.get("num_credit_inquiries", 2)
        if inquiries > 2:
            tips.append({
                "title": "Limit New Credit Applications",
                "action": "Avoid applying for new credit for the next 6 months",
                "impact": "Low",
                "timeframe": "6-12 months",
                "points": "5-10"
            })
        
        return tips
    
    def _generate_mock_chat_response(self, message: str, context: Dict[str, Any] = None) -> str:
        """Generate mock chat response when API is not available"""
        
        message_lower = message.lower()
        score = context.get("score", 700) if context else 700
        
        if "improve" in message_lower:
            return f"Based on your current score of {score}, the best ways to improve are: 1) Keep credit utilization below 30%, 2) Always pay on time, and 3) Avoid opening too many new accounts. Would you like specific advice on any of these?"
        
        elif "utilization" in message_lower:
            return "Credit utilization is the percentage of your available credit that you're using. For example, if you have a $10,000 limit and $3,000 balance, your utilization is 30%. Keeping it below 30% (ideally under 10%) is one of the fastest ways to improve your score."
        
        elif "payment" in message_lower:
            return "Payment history is the most important factor, making up about 35% of your score. Even one late payment can hurt your score significantly. Setting up autopay for at least the minimum payment is the easiest way to protect your score."
        
        else:
            return f"I'm here to help with any questions about your credit score of {score}. You can ask me about how to improve your score, what factors affect it, or any other credit-related questions!"
    
    def _parse_tips_response(self, response: str) -> List[Dict]:
        """Parse AI response into structured tips"""
        # This would parse the actual AI response
        # For now, return mock data
        return self._generate_mock_tips(700, {}, {})


# Singleton instance
gemini_service = GeminiService()
