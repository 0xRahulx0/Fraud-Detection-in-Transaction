"""
Rule-based Fraud Detection - Business logic for fraud checks
"""

def check_card_fraud(amount, time_hour):
    """Check card transaction for fraud indicators"""
    reasons = []
    is_fraud = False
    
    if amount > 3000:
        reasons.append(f"High amount: ${amount:,.2f}")
        is_fraud = True
    
    if time_hour < 3 or time_hour > 23:
        reasons.append(f"Unusual time: {time_hour:.1f}h")
        is_fraud = True
    
    return is_fraud, reasons

def check_transfer_fraud(amount, sender_old, sender_new, receiver_old, receiver_new):
    """Check transfer transaction for fraud indicators"""
    reasons = []
    is_fraud = False
    
    # Balance validation
    if abs((receiver_new - receiver_old) - amount) > 0.01:
        reasons.append("CRITICAL: Receiver balance mismatch")
        is_fraud = True
    
    if abs((sender_old - sender_new) - amount) > 0.01:
        reasons.append("CRITICAL: Sender balance mismatch")
        is_fraud = True
    
    if sender_new < 0:
        reasons.append("CRITICAL: Negative sender balance")
        is_fraud = True
    
    # Transfer ratio check
    if sender_old > 0 and amount > sender_old * 0.8:
        ratio = (amount / sender_old) * 100
        reasons.append(f"Large transfer: {ratio:.1f}% of balance")
        is_fraud = True
    
    return is_fraud, reasons

def check_cashout_fraud(withdrawal, balance_before, balance_after):
    """Check cash withdrawal for fraud indicators"""
    reasons = []
    is_fraud = False
    
    # Balance validation
    if abs((balance_before - balance_after) - withdrawal) > 0.01:
        reasons.append("CRITICAL: Balance calculation error")
        is_fraud = True
    
    if balance_after < 0:
        reasons.append("CRITICAL: Negative balance")
        is_fraud = True
    
    # Withdrawal ratio check
    if balance_before > 0 and withdrawal > balance_before * 0.75:
        ratio = (withdrawal / balance_before) * 100
        reasons.append(f"Large withdrawal: {ratio:.1f}% of balance")
        is_fraud = True
    
    return is_fraud, reasons
