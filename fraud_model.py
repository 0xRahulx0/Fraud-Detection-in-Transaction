"""
Fraud Detection Model - Main prediction interface
Combines ML model with rule-based checks
"""
import json
import os
from model_trainer import train_fraud_model
from fraud_rules import check_card_fraud, check_transfer_fraud, check_cashout_fraud

# Initialize model
model, scaler = train_fraud_model()
feedback_file = 'fraud_feedback.json'

def prepare_features(transaction_type, **kwargs):
    """Convert transaction data to feature vector"""
    features = [0.0] * 8
    
    if transaction_type == 'Card':
        features[0] = kwargs.get('amount', 0)
        features[1] = 1 if kwargs.get('card_type') == 'credit' else 0
        features[2] = kwargs.get('time_hour', 12)
        features[7] = 0
        
    elif transaction_type == 'Transfer':
        features[0] = kwargs.get('amount', 0)
        features[3] = kwargs.get('receiver_balance_old', 0)
        features[4] = kwargs.get('receiver_balance_new', 0)
        features[5] = kwargs.get('sender_balance_old', 0)
        features[6] = kwargs.get('sender_balance_new', 0)
        features[7] = 1
        
    else:  # Cash Out
        features[0] = kwargs.get('withdrawal_amount', 0)
        features[5] = kwargs.get('balance_before', 0)
        features[6] = kwargs.get('balance_after', 0)
        features[7] = 2
    
    return features

def predict_fraud(transaction_type, **kwargs):
    """
    Predict if transaction is fraudulent
    Returns: dict with 'result', 'reasons', and 'confidence'
    """
    # Prepare features for ML model
    features = prepare_features(transaction_type, **kwargs)
    features_scaled = scaler.transform([features])
    
    # Get ML prediction
    ml_pred = model.predict(features_scaled)[0]
    ml_confidence = model.predict_proba(features_scaled)[0][1]
    
    # Apply rule-based checks
    rule_fraud = False
    reasons = []
    
    if transaction_type == 'Card':
        rule_fraud, reasons = check_card_fraud(
            kwargs.get('amount', 0),
            kwargs.get('time_hour', 12)
        )
    elif transaction_type == 'Transfer':
        rule_fraud, reasons = check_transfer_fraud(
            kwargs.get('amount', 0),
            kwargs.get('sender_balance_old', 0),
            kwargs.get('sender_balance_new', 0),
            kwargs.get('receiver_balance_old', 0),
            kwargs.get('receiver_balance_new', 0)
        )
    else:  # Cash Out
        rule_fraud, reasons = check_cashout_fraud(
            kwargs.get('withdrawal_amount', 0),
            kwargs.get('balance_before', 0),
            kwargs.get('balance_after', 0)
        )
    
    # Combine ML and rule-based results
    # Rule-based checks override ML for critical issues
    final_result = 'Fraud' if (rule_fraud or ml_pred == 1) else 'Legit'
    
    if not reasons and final_result == 'Fraud':
        reasons.append(f"ML model detected fraud (confidence: {ml_confidence*100:.1f}%)")
    
    return {
        'result': final_result,
        'reasons': reasons,
        'confidence': ml_confidence
    }

def load_feedback_data():
    """Load user feedback from file"""
    if os.path.exists(feedback_file):
        try:
            with open(feedback_file, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_feedback_data(feedback_list):
    """Save user feedback to file"""
    with open(feedback_file, 'w') as f:
        json.dump(feedback_list, f, indent=2)

def correct_prediction(transaction_data, correct_label):
    """
    Save user feedback for model improvement
    transaction_data: dict with transaction details
    correct_label: 'Fraud' or 'Legit'
    """
    feedback_list = load_feedback_data()
    
    feedback_entry = {
        'transaction_type': transaction_data['transaction_type'],
        'data': transaction_data,
        'correct_label': correct_label
    }
    
    feedback_list.append(feedback_entry)
    save_feedback_data(feedback_list)
    
    return f"Feedback saved! Total corrections: {len(feedback_list)}"
