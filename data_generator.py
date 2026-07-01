"""
Data Generator Module - Creates synthetic fraud detection dataset
"""
import numpy as np
import pandas as pd

def generate_fraud_data(n_samples=20000):
    """Generate synthetic dataset with fraud patterns"""
    np.random.seed(42)
    data = []
    
    for _ in range(n_samples):
        trans_type = np.random.choice(['Card', 'Transfer', 'CashOut'])
        is_fraud = 0
        
        if trans_type == 'Card':
            # Card transaction features
            amount = np.random.uniform(10, 5000)
            card_type = np.random.choice([0, 1])
            time_hour = np.random.uniform(0, 24)
            
            # Fraud rules: High amount + late/early hours
            if amount > 3000 and (time_hour < 3 or time_hour > 23):
                is_fraud = 1
            
            features = [amount, card_type, time_hour, 0, 0, 0, 0, 0]
            
        elif trans_type == 'Transfer':
            # Transfer transaction features
            sender_balance = np.random.uniform(100, 50000)
            amount = np.random.uniform(50, 10000)
            sender_new = sender_balance - amount
            receiver_balance = np.random.uniform(100, 50000)
            receiver_new = receiver_balance + amount
            
            # Fraud rules: Negative balance or >80% transfer
            if sender_new < 0 or amount > sender_balance * 0.8:
                is_fraud = 1
            
            features = [amount, 0, 0, receiver_balance, receiver_new, 
                       sender_balance, sender_new, 1]
            
        else:  # CashOut
            # Cash withdrawal features
            balance_before = np.random.uniform(100, 50000)
            withdrawal = np.random.uniform(20, 5000)
            balance_after = balance_before - withdrawal
            
            # Fraud rules: Negative balance or >75% withdrawal
            if balance_after < 0 or withdrawal > balance_before * 0.75:
                is_fraud = 1
            
            features = [withdrawal, 0, 0, 0, 0, balance_before, balance_after, 2]
        
        # Add noise for realism (10% random flip)
        if np.random.random() < 0.1:
            is_fraud = 1 - is_fraud
        
        features.append(is_fraud)
        data.append(features)
    
    columns = ['amount', 'card_type', 'time_hour', 'receiver_old', 
               'receiver_new', 'sender_old', 'sender_new', 'trans_type', 'is_fraud']
    return pd.DataFrame(data, columns=columns)


if __name__ == "__main__":
    # Generate dataset
    df = generate_fraud_data(n_samples=20000)

    # Save to CSV
    df.to_csv("fraud_dataset.csv", index=False)
    print("CSV file 'fraud_dataset.csv' created successfully!")
