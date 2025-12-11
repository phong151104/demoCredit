"""
Input Validators for Credit Scoring System
"""
from typing import Dict, Any, Tuple, List


def validate_user_inputs(inputs: Dict[str, Any]) -> Tuple[bool, List[str]]:
    """
    Validate all user inputs
    
    Args:
        inputs: Dictionary of user inputs
        
    Returns:
        Tuple of (is_valid, list of error messages)
    """
    errors = []
    
    # Age validation
    age = inputs.get("age")
    if age is not None:
        if age < 18:
            errors.append("Age must be at least 18 years old")
        elif age > 120:
            errors.append("Please enter a valid age")
    
    # Income validation
    income = inputs.get("annual_income")
    if income is not None:
        if income < 0:
            errors.append("Annual income cannot be negative")
    
    # Credit utilization validation
    utilization = inputs.get("credit_utilization")
    if utilization is not None:
        if utilization < 0 or utilization > 100:
            errors.append("Credit utilization must be between 0% and 100%")
    
    # On-time payments validation
    on_time = inputs.get("on_time_payments")
    if on_time is not None:
        if on_time < 0 or on_time > 100:
            errors.append("On-time payment rate must be between 0% and 100%")
    
    # Debt-to-income validation
    dti = inputs.get("debt_to_income")
    if dti is not None:
        if dti < 0 or dti > 100:
            errors.append("Debt-to-income ratio must be between 0% and 100%")
    
    # Late payments validation
    for field in ["late_payments_30", "late_payments_60", "late_payments_90"]:
        value = inputs.get(field)
        if value is not None and value < 0:
            errors.append(f"{field.replace('_', ' ').title()} cannot be negative")
    
    # Credit history length validation
    history = inputs.get("credit_history_length")
    if history is not None:
        if history < 0:
            errors.append("Credit history length cannot be negative")
        elif history > 720:  # 60 years
            errors.append("Please enter a valid credit history length")
    
    # Number of accounts validation
    accounts = inputs.get("num_credit_accounts")
    if accounts is not None:
        if accounts < 0:
            errors.append("Number of credit accounts cannot be negative")
    
    # Credit inquiries validation
    inquiries = inputs.get("num_credit_inquiries")
    if inquiries is not None:
        if inquiries < 0:
            errors.append("Number of credit inquiries cannot be negative")
    
    # Negative items validation
    for field in ["bankruptcies", "collections", "public_records"]:
        value = inputs.get(field)
        if value is not None and value < 0:
            errors.append(f"{field.title()} count cannot be negative")
    
    return len(errors) == 0, errors


def sanitize_inputs(inputs: Dict[str, Any]) -> Dict[str, Any]:
    """
    Sanitize and clean user inputs
    
    Args:
        inputs: Raw user inputs
        
    Returns:
        Sanitized inputs
    """
    sanitized = {}
    
    for key, value in inputs.items():
        if isinstance(value, (int, float)):
            # Ensure non-negative for count fields
            if key in ["late_payments_30", "late_payments_60", "late_payments_90",
                       "bankruptcies", "collections", "public_records",
                       "num_credit_accounts", "num_credit_inquiries"]:
                sanitized[key] = max(0, int(value))
            # Ensure percentage fields are within 0-100
            elif key in ["credit_utilization", "on_time_payments", "debt_to_income"]:
                sanitized[key] = max(0, min(100, float(value)))
            else:
                sanitized[key] = value
        elif isinstance(value, str):
            sanitized[key] = value.strip()
        else:
            sanitized[key] = value
    
    return sanitized


def get_default_inputs() -> Dict[str, Any]:
    """
    Get default input values
    
    Returns:
        Dictionary of default values
    """
    return {
        "age": 30,
        "annual_income": 50000,
        "employment_length": 5,
        "credit_history_length": 60,
        "num_credit_accounts": 5,
        "num_credit_inquiries": 2,
        "total_debt": 20000,
        "credit_utilization": 30,
        "debt_to_income": 25,
        "on_time_payments": 95,
        "late_payments_30": 0,
        "late_payments_60": 0,
        "late_payments_90": 0,
        "bankruptcies": 0,
        "collections": 0,
        "public_records": 0
    }
