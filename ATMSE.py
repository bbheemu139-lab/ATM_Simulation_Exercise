import streamlit as st
import os
from datetime import datetime

ACCOUNT_FILE = "account.txt"
TRANSACTION_FILE = "transactions.txt"

# -------------------- Initialize Account --------------------
def initialize_account():
    if not os.path.exists(ACCOUNT_FILE):
        with open(ACCOUNT_FILE, "w") as f:
            f.write("1234,5000")

initialize_account()

# -------------------- Read Data --------------------
def read_account_data():
    try:
        with open(ACCOUNT_FILE, "r") as file:
            pin, balance = file.read().strip().split(",")
            return pin, float(balance)
    except:
        return None, 0

# -------------------- Write Data --------------------
def write_account_data(pin, balance):
    with open(ACCOUNT_FILE, "w") as file:
        file.write(f"{pin},{balance}")

# -------------------- Transaction Log --------------------
def log_transaction(transaction_type, amount, balance):
    with open(TRANSACTION_FILE, "a") as file:
        now = datetime.now()
        file.write(f"{now} | {transaction_type} | Amount: {amount} | Balance: {balance}\n")

# -------------------- Streamlit UI --------------------
st.title("🏦 ATM Banking App")

menu = ["Login", "Withdraw", "Deposit", "Balance", "Statement", "Change PIN"]
choice = st.sidebar.selectbox("Menu", menu)

stored_pin, balance = read_account_data()

# -------------------- Login --------------------
if choice == "Login":
    st.subheader("🔐 Login")
    pin = st.text_input("Enter PIN", type="password")

    if st.button("Login"):
        if pin == stored_pin:
            st.success("Login Successful")
            st.session_state["login"] = True
        else:
            st.error("Wrong PIN")

# -------------------- Withdraw --------------------
elif choice == "Withdraw":
    if st.session_state.get("login"):
        st.subheader("💸 Withdraw Money")
        amount = st.number_input("Enter Amount", min_value=0)

        if st.button("Withdraw"):
            if amount <= 0:
                st.error("Enter valid amount")
            elif amount % 100 != 0:
                st.error("Amount must be multiple of 100")
            elif amount > balance:
                st.error("Insufficient balance")
            else:
                balance -= amount
                write_account_data(stored_pin, balance)
                log_transaction("Withdraw", amount, balance)
                st.success(f"Withdrawn ₹{amount}")
    else:
        st.warning("Please login first")

# -------------------- Deposit --------------------
elif choice == "Deposit":
    if st.session_state.get("login"):
        st.subheader("💰 Deposit Money")
        amount = st.number_input("Enter Amount", min_value=0)

        if st.button("Deposit"):
            if amount <= 0:
                st.error("Enter valid amount")
            else:
                balance += amount
                write_account_data(stored_pin, balance)
                log_transaction("Deposit", amount, balance)
                st.success(f"Deposited ₹{amount}")
    else:
        st.warning("Login first")

# -------------------- Balance --------------------
elif choice == "Balance":
    if st.session_state.get("login"):
        st.subheader("💳 Current Balance")
        st.info(f"₹ {balance}")
    else:
        st.warning("Login first")

# -------------------- Statement --------------------
elif choice == "Statement":
    if st.session_state.get("login"):
        st.subheader("📄 Transaction History")
        if os.path.exists(TRANSACTION_FILE):
            with open(TRANSACTION_FILE, "r") as file:
                data = file.readlines()
                for line in data:
                    st.text(line)
        else:
            st.info("No transactions found")
    else:
        st.warning("Login first")

# -------------------- Change PIN --------------------
elif choice == "Change PIN":
    if st.session_state.get("login"):
        st.subheader("🔄 Change PIN")

        old_pin = st.text_input("Old PIN", type="password")
        new_pin = st.text_input("New PIN", type="password")
        confirm_pin = st.text_input("Confirm PIN", type="password")

        if st.button("Change PIN"):
            if old_pin != stored_pin:
                st.error("Wrong PIN")
            elif new_pin != confirm_pin:
                st.error("PIN mismatch")
            else:
                write_account_data(new_pin, balance)
                st.success("PIN Changed Successfully")
    else:
        st.warning("Login first")