# Fraud Detection System - ML Mini Project

A machine learning-based fraud detection system for financial transactions with an interactive Streamlit interface.

## 📁 Project Structure

```
fraud-detection/
│
├── data_generator.py      # Generates synthetic fraud dataset
├── model_trainer.py       # Trains ML model (Logistic Regression)
├── fraud_rules.py         # Rule-based fraud detection logic
├── fraud_model.py         # Main prediction interface
├── app.py                 # Streamlit web application
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

## 🚀 Features

- **Three Transaction Types**: Card, Transfer, Cash Out
- **Hybrid Detection**: Combines ML model with rule-based checks
- **Interactive UI**: User-friendly Streamlit interface
- **Feedback Learning**: Collects user corrections for improvement
- **Real-time Analysis**: Instant fraud prediction with explanations

## 🛠️ Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
streamlit run app.py
```

## 📊 How It Works

1. **Data Generation**: Creates synthetic transaction data with fraud patterns
2. **Model Training**: Trains Logistic Regression model with 80-20 split
3. **Rule-Based Checks**: Validates transactions using business rules
4. **Prediction**: Combines ML and rules for final decision
5. **Feedback Loop**: Learns from user corrections

## 🎯 Fraud Detection Rules

- **Card**: Amount > $3000 + Time (0-3 AM or 11 PM-12 AM)
- **Transfer**: Balance mismatch or transfer > 80% of balance
- **Cash Out**: Balance mismatch or withdrawal > 75% of balance

## 👨‍🎓 Educational Purpose

This is a student mini project demonstrating:
- Machine Learning classification
- Feature engineering
- Model evaluation
- Web application development
- User feedback integration

## 📝 Future Enhancements

- Add more transaction types
- Implement deep learning models
- Real-time model retraining
- Transaction history tracking
- Advanced visualization
