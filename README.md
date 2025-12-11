# 💳 Credit Scoring System

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.29+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An advanced credit scoring platform with AI-powered explanations and personalized recommendations.

![Credit Scoring System](https://via.placeholder.com/800x400/0E1117/4A90D9?text=Credit+Scoring+System)

## ✨ Features

- **🎯 Credit Score Assessment**: Calculate credit scores based on multiple financial factors
- **📊 SHAP Explanations**: Understand which factors impact your score the most
- **🤖 AI-Powered Insights**: Get personalized explanations and improvement tips using Gemini AI
- **💬 Interactive Chat**: Ask questions about your credit score and receive tailored advice
- **📈 Visual Analytics**: Beautiful visualizations of score factors and trends
- **🌙 Dark Theme**: Professional dark blue theme for comfortable viewing

## 🏗️ Project Structure

```
credit-scoring-system/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Main Streamlit application
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py         # Application settings
│   │   └── theme.py            # Theme configuration
│   ├── components/
│   │   ├── __init__.py
│   │   ├── header.py           # Header component
│   │   ├── sidebar.py          # Sidebar navigation
│   │   ├── score_display.py    # Score visualization
│   │   ├── input_form.py       # Input form component
│   │   ├── shap_display.py     # SHAP visualizations
│   │   ├── chat.py             # Chat interface
│   │   └── explanation.py      # AI explanations
│   ├── services/
│   │   ├── __init__.py
│   │   ├── scoring_service.py  # Score calculation
│   │   ├── shap_service.py     # SHAP analysis
│   │   └── gemini_service.py   # Gemini AI integration
│   └── utils/
│       ├── __init__.py
│       ├── validators.py       # Input validation
│       └── helpers.py          # Helper functions
├── requirements.txt
├── run.py                      # Application entry point
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/credit-scoring-system.git
   cd credit-scoring-system
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your Gemini API key
   ```

5. **Run the application**
   ```bash
   streamlit run app/main.py
   ```

   Or use the run script:
   ```bash
   python run.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:8501`

## 📖 Usage

### Score Assessment

1. Navigate to "🎯 Score Assessment" in the sidebar
2. Fill in your financial information across different categories:
   - Personal Information (age, income, employment)
   - Credit History (history length, number of accounts)
   - Debt Information (total debt, utilization, DTI)
   - Payment History (on-time payments, late payments)
   - Other Factors (bankruptcies, collections)
3. Click "Calculate Score" to see your result

### Analysis

1. After calculating your score, go to "📊 Analysis"
2. View the Feature Impact tab to see SHAP values
3. Check Score Breakdown for a waterfall chart
4. Read Recommendations for personalized improvement tips

### AI Assistant

1. Navigate to "💬 AI Assistant"
2. Ask questions about your credit score
3. Get personalized advice based on your profile
4. Use quick action buttons for common questions

## 🔧 Configuration

### Theme Customization

Edit `app/config/theme.py` to customize colors:

```python
class ThemeConfig:
    PRIMARY_COLOR = "#4A90D9"
    BG_PRIMARY = "#0E1117"
    # ... more colors
```

### Input Fields

Modify `app/config/settings.py` to add or change input fields:

```python
INPUT_FIELDS = {
    "personal_info": [
        {"name": "age", "label": "Age", "type": "number", ...},
        # Add more fields
    ],
    # ... more categories
}
```

## 🔮 Future Integrations

This project is designed for easy expansion:

### Adding a Real ML Model

1. Train your model and save it (e.g., `model.pkl`)
2. Update `app/services/scoring_service.py`:
   ```python
   def __init__(self):
       self.model = joblib.load('path/to/model.pkl')
   
   def calculate_score(self, user_inputs):
       features = self._prepare_features(user_inputs)
       score = self.model.predict(features)
       return score
   ```

### Integrating Real SHAP

1. Update `app/services/shap_service.py`:
   ```python
   import shap
   
   def __init__(self, model):
       self.explainer = shap.TreeExplainer(model)
   
   def calculate_shap_values(self, features):
       return self.explainer.shap_values(features)
   ```

### Enabling Gemini AI

1. Get your API key from [Google AI Studio](https://makersuite.google.com/)
2. Add to `.env`:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
3. The service will automatically use the real API

## 📊 FICO Score Categories

| Category | Score Range | Description |
|----------|-------------|-------------|
| Exceptional | 800-850 | Top tier, best rates |
| Very Good | 740-799 | Above average |
| Good | 670-739 | Near or slightly above average |
| Fair | 580-669 | Below average |
| Poor | 300-579 | Well below average |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) for the amazing web framework
- [SHAP](https://shap.readthedocs.io/) for model explainability
- [Google Gemini](https://deepmind.google/technologies/gemini/) for AI capabilities

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

Made with ❤️ for better financial literacy
