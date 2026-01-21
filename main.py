import streamlit as st
import uuid


# ------------------ OOP CLASSES ------------------

class BankAccount:
    def __init__(self, username, balance):
        self.username = username
        self.balance = balance
        self.accountNumber = uuid.uuid4().int % 10**12

    def depositAccount(self, amount):
        self.balance += amount
        return f"Deposited successfully. New balance: {self.balance}"

    def withdrawAccount(self, amount):
        if amount > self.balance:
            return "Insufficient Balance"
        self.balance -= amount
        return f"Transaction Successful\nCurrent balance: {self.balance}"

    def checkBalance(self):
        return self.balance


class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, username, balance):
        account = BankAccount(username, balance)
        self.accounts[account.accountNumber] = account
        return account.accountNumber

    def delete_account(self, account_number):
        if account_number in self.accounts:
            del self.accounts[account_number]
            return "Account deleted successfully"
        return "Account not found"

    def get_account(self, account_number):
        return self.accounts.get(account_number, None)


# ------------------ STREAMLIT SETUP ------------------

st.set_page_config(page_title="Bank Management System", layout="centered")

st.title("🏦 Bank Management System")
st.write("A simple OOP-based banking application using Streamlit")

# Initialize Bank in session state
if "bank" not in st.session_state:
    st.session_state.bank = Bank()

bank = st.session_state.bank

# ------------------ MENU ------------------

menu = st.selectbox(
    "Select an Operation",
    [
        "Create Account",
        "Deposit Amount",
        "Withdraw Amount",
        "Check Balance",
        "Delete Account"
    ]
)

# ------------------ CREATE ACCOUNT ------------------

if menu == "Create Account":
    st.subheader("Create New Account")

    name = st.text_input("Account Holder Name")
    balance = st.number_input("Initial Balance", min_value=0.0, step=100.0)

    if st.button("Create Account"):
        if name.strip() == "":
            st.error("Please enter account holder name")
        else:
            acc_no = bank.create_account(name, balance)
            st.success("Account created successfully!")
            st.write(f"**Account Number:** {acc_no}")

# ------------------ DEPOSIT ------------------

elif menu == "Deposit Amount":
    st.subheader("Deposit Amount")

    acc_no = st.number_input("Account Number", step=1)
    amount = st.number_input("Deposit Amount", min_value=0.0, step=100.0)

    if st.button("Deposit"):
        account = bank.get_account(int(acc_no))
        if account:
            st.success(account.depositAccount(amount))
        else:
            st.error("Account not found")

# ------------------ WITHDRAW ------------------

elif menu == "Withdraw Amount":
    st.subheader("Withdraw Amount")

    acc_no = st.number_input("Account Number", step=1)
    amount = st.number_input("Withdraw Amount", min_value=0.0, step=100.0)

    if st.button("Withdraw"):
        account = bank.get_account(int(acc_no))
        if account:
            result = account.withdrawAccount(amount)
            if "Insufficient" in result:
                st.error(result)
            else:
                st.success(result)
        else:
            st.error("Account not found")

# ------------------ CHECK BALANCE ------------------

elif menu == "Check Balance":
    st.subheader("Check Account Balance")

    acc_no = st.number_input("Account Number", step=1)

    if st.button("Check Balance"):
        account = bank.get_account(int(acc_no))
        if account:
            st.info(
                f"Account Holder: {account.username}\n"
                f"Account Number: {account.accountNumber}\n"
                f"Current Balance: {account.balance}"
            )
        else:
            st.error("Account not found")

# ------------------ DELETE ACCOUNT ------------------

elif menu == "Delete Account":
    st.subheader("Delete Account")

    acc_no = st.number_input("Account Number", step=1)

    if st.button("Delete Account"):
        result = bank.delete_account(int(acc_no))
        if "successfully" in result:
            st.success(result)
        else:
            st.error(result)
