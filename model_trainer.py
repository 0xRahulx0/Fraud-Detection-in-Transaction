"""
Model Training Module - Trains ML model for fraud detection
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix
import matplotlib.pyplot as plt
import numpy as np

# Use non-interactive backend for better display
plt.switch_backend('TkAgg')

def train_fraud_model():
    """Train logistic regression model on fraud data"""
    # Read dataset from CSV
    df = pd.read_csv("fraud_dataset.csv")

    # Separate features and target
    X = df.drop('is_fraud', axis=1)
    y = df['is_fraud']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = LogisticRegression(random_state=42, max_iter=1000)
    model.fit(X_train_scaled, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test_scaled)
    accuracy = accuracy_score(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)
    
    print(f"Model Accuracy: {accuracy:.2%}")
    print(f"Confusion Matrix:\n{conf_matrix}")
    
    return model, scaler

def test_different_parameters():
    """Test model accuracy with different hyperparameters and visualize as bar graph"""
    df = pd.read_csv("fraud_dataset.csv")
    X = df.drop('is_fraud', axis=1)
    y = df['is_fraud']
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Test different C values (regularization parameter)
    c_values = [0.001, 0.01, 0.1, 1, 10, 100]
    accuracies_c = []
    
    print("Testing different C (regularization) values...")
    for c in c_values:
        model = LogisticRegression(C=c, random_state=42, max_iter=1000)
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        accuracies_c.append(accuracy)
        print(f"C={c}: Accuracy = {accuracy:.4f}")
    
    # Test different max_iter values
    max_iters = [100, 500, 1000, 2000, 5000]
    accuracies_iter = []
    
    print("\nTesting different max_iter values...")
    for max_iter in max_iters:
        model = LogisticRegression(random_state=42, max_iter=max_iter)
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
        accuracy = accuracy_score(y_test, y_pred)
        accuracies_iter.append(accuracy)
        print(f"max_iter={max_iter}: Accuracy = {accuracy:.4f}")
    
    # Create bar graphs
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Graph 1: C values
    bars1 = ax1.bar([str(c) for c in c_values], accuracies_c, color='steelblue', edgecolor='black')
    ax1.set_xlabel('C (Regularization Parameter)', fontsize=12)
    ax1.set_ylabel('Accuracy', fontsize=12)
    ax1.set_title('Model Accuracy vs Regularization Parameter (C)', fontsize=13, fontweight='bold')
    ax1.set_ylim([min(accuracies_c) * 0.95, max(accuracies_c) * 1.02])
    ax1.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.4f}', ha='center', va='bottom', fontsize=10)
    
    # Graph 2: max_iter values
    bars2 = ax2.bar([str(m) for m in max_iters], accuracies_iter, color='darkgreen', edgecolor='black')
    ax2.set_xlabel('Max Iterations', fontsize=12)
    ax2.set_ylabel('Accuracy', fontsize=12)
    ax2.set_title('Model Accuracy vs Max Iterations', fontsize=13, fontweight='bold')
    ax2.set_ylim([min(accuracies_iter) * 0.95, max(accuracies_iter) * 1.02])
    ax2.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.4f}', ha='center', va='bottom', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('parameter_accuracy_graph.png', dpi=300, bbox_inches='tight')
    print("\nGraph saved as 'parameter_accuracy_graph.png'")
    plt.show()

if __name__ == "__main__":
    model, scaler = train_fraud_model()
    print("\n" + "="*50)
    test_different_parameters()