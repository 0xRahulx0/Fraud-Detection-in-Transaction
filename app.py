"""
Fraud Detection Streamlit App
Interactive UI for fraud detection system
"""
import streamlit as st
from fraud_model import predict_fraud, correct_prediction, load_feedback_data

# Page configuration
st.set_page_config(page_title="Fraud Detection", page_icon="🔍")
st.title("🔍 Fraud Detection System")
st.markdown("### Check if a transaction is fraudulent or legitimate")

# Initialize session state for transaction data
if 'trans_data' not in st.session_state:
    st.session_state.trans_data = None
if 'result' not in st.session_state:
    st.session_state.result = None

# Transaction type selector
trans_type = st.selectbox("Transaction Type:", ["Card", "Transfer", "Cash Out"])

# Card Transaction
if trans_type == "Card":
    st.subheader("💳 Card Transaction")
    
    col1, col2 = st.columns(2)
    with col1:
        amount = st.number_input("Amount ($)", min_value=0.0, value=100.0, step=10.0)
        card_type = st.selectbox("Card Type", ["debit", "credit"])
    with col2:
        time_hour = st.number_input("Time (Hour)", min_value=0.0, max_value=24.0, value=12.0, step=0.5)
    
    st.caption("💡 High amounts (>$3000) or unusual hours may be flagged")
    
    if st.button("🔍 Check Transaction", use_container_width=True):
        st.session_state.trans_data = {
            'transaction_type': 'Card',
            'amount': amount,
            'card_type': card_type,
            'time_hour': time_hour
        }
        st.session_state.result = predict_fraud(
            transaction_type="Card",
            amount=amount,
            card_type=card_type,
            time_hour=time_hour
        )

# Transfer Transaction
elif trans_type == "Transfer":
    st.subheader("💸 Transfer Transaction")
    
    col1, col2 = st.columns(2)
    with col1:
        amount = st.number_input("Transfer Amount ($)", min_value=0.0, value=500.0, step=50.0)
        sender_old = st.number_input("Sender Balance (Before) ($)", min_value=0.0, value=2000.0, step=100.0)
        sender_new = st.number_input("Sender Balance (After) ($)", min_value=0.0, value=1500.0, step=100.0)
    with col2:
        st.write("")  # Spacing
        receiver_old = st.number_input("Receiver Balance (Before) ($)", min_value=0.0, value=1000.0, step=100.0)
        receiver_new = st.number_input("Receiver Balance (After) ($)", min_value=0.0, value=1500.0, step=100.0)
    
    st.caption("💡 Large transfers (>80% of balance) or negative balances are flagged")
    
    if st.button("🔍 Check Transaction", use_container_width=True):
        st.session_state.trans_data = {
            'transaction_type': 'Transfer',
            'amount': amount,
            'receiver_balance_old': receiver_old,
            'receiver_balance_new': receiver_new,
            'sender_balance_old': sender_old,
            'sender_balance_new': sender_new
        }
        st.session_state.result = predict_fraud(
            transaction_type="Transfer",
            amount=amount,
            receiver_balance_old=receiver_old,
            receiver_balance_new=receiver_new,
            sender_balance_old=sender_old,
            sender_balance_new=sender_new
        )

# Cash Out Transaction
else:
    st.subheader("💰 Cash Withdrawal")
    
    col1, col2 = st.columns(2)
    with col1:
        withdrawal = st.number_input("Withdrawal Amount ($)", min_value=0.0, value=200.0, step=20.0)
        balance_before = st.number_input("Balance (Before) ($)", min_value=0.0, value=1000.0, step=100.0)
    with col2:
        st.write("")  # Spacing
        balance_after = st.number_input("Balance (After) ($)", min_value=0.0, value=800.0, step=100.0)
    
    st.caption("💡 Large withdrawals (>75% of balance) or negative balances are flagged")
    
    if st.button("🔍 Check Transaction", use_container_width=True):
        st.session_state.trans_data = {
            'transaction_type': 'Cash Out',
            'withdrawal_amount': withdrawal,
            'balance_before': balance_before,
            'balance_after': balance_after
        }
        st.session_state.result = predict_fraud(
            transaction_type="Cash Out",
            withdrawal_amount=withdrawal,
            balance_before=balance_before,
            balance_after=balance_after
        )

# Display Results
if st.session_state.result:
    st.markdown("---")
    
    result = st.session_state.result
    
    if result['result'] == "Fraud":
        st.error(f"⚠️ **FRAUD DETECTED**")
        if result.get('reasons'):
            st.markdown("**Reasons:**")
            for reason in result['reasons']:
                st.markdown(f"• {reason}")
    else:
        st.success(f"✅ **LEGITIMATE TRANSACTION**")
        if result.get('reasons'):
            st.info("Note: " + " ".join(result['reasons']))
    
    if 'confidence' in result:
        confidence = result['confidence'] * 100 if result['result'] == "Fraud" else (1 - result['confidence']) * 100
        st.caption(f"Confidence: {confidence:.1f}%")
    
    # Feedback Section
    st.markdown("---")
    st.markdown("### 📝 Feedback")
    st.caption("Help improve the model by reporting incorrect predictions")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("✅ Correct", use_container_width=True):
            st.success("Thank you for confirming!")
    
    with col2:
        if st.button("❌ Wrong", use_container_width=True):
            st.session_state.show_feedback_form = True
    
    # Show feedback form if needed
    if st.session_state.get('show_feedback_form', False):
        correct_label = st.radio(
            "What should it be?",
            ["Fraud", "Legit"],
            key="feedback"
        )
        if st.button("Submit Feedback", use_container_width=True):
            if st.session_state.trans_data:
                msg = correct_prediction(st.session_state.trans_data, correct_label)
                st.success(f"✅ {msg}")
                st.balloons()
                st.session_state.show_feedback_form = False
            else:
                st.error("Error: Transaction data not found")
    
    # Show feedback count
    feedback_count = len(load_feedback_data())
    if feedback_count > 0:
        st.caption(f"📊 Model has {feedback_count} feedback example(s)")

# Sidebar
with st.sidebar:
    st.header("📋 About")
    st.markdown("""
    **Fraud Detection System**
    
    This app uses Machine Learning to detect fraudulent transactions.
    
    **Features:**
    - Card transactions
    - Money transfers
    - Cash withdrawals
    - Real-time prediction
    - User feedback learning
    
    **How it works:**
    1. Enter transaction details
    2. Click "Check Transaction"
    3. View fraud analysis
    4. Provide feedback if needed
    """)
    
    st.markdown("---")
    st.caption("Built with Streamlit & scikit-learn")
