  #streamlit UI (front-end interface of your python)
# import helpers and menu
import streamlit as st
from hello import Bank

st.set_page_config(page_title="Simple Bank App", layout="centered")
st.title("🏦 Welcome to Streamlit Bank")


def show(ok, msg):
    (st.success if ok else st.error)(msg)


def get_pin(text):
    if text.isdigit():
        return int(text)
    st.error("PIN must contain digits only")
    return None

# create account
menu = st.sidebar.selectbox(
    "Choose Action",
    ["Create Account", "Deposit", "Withdraw", "Show Details", "Update Info", "Delete Account"])



if menu == "Create Account":
    st.subheader("Create New Account")
    name = st.text_input("Your Name")
    age = st.number_input("Your Age", min_value=0, step=1)
    email = st.text_input("Your Email")
    pin = st.text_input("4-digit PIN", type="password")

    if st.button("Create"):
        p = get_pin(pin)
        if p is not None:
            user, msg = Bank.create_account(name, int(age), email, p)
            show(user is not None, msg)
            if user:
                st.info(f"Your Account Number: {user['accountNo.']}")
                st.warning("Please note it down. You need it for every transaction.")


# deposite and withdraw
elif menu == "Deposit":
    st.subheader("Deposit Money")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        p = get_pin(pin)
        if p is not None:
            show(*Bank.deposit(acc_no, p, int(amount)))

elif menu == "Withdraw":
    st.subheader("Withdraw Money")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        p = get_pin(pin)
        if p is not None:
            show(*Bank.withdraw(acc_no, p, int(amount)))



# show detail
elif menu == "Show Details":
    st.subheader("Account Details")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show"):
        p = get_pin(pin)
        if p is not None:
            user = Bank.find_user(acc_no, p)
            if user:
                st.json({k: v for k, v in user.items() if k != "pin"})
            else:
                st.error("No account found")





# update and delete
elif menu == "Update Info":
    st.subheader("Update Your Info")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("Current PIN", type="password")
    name = st.text_input("New Name (Optional)")
    email = st.text_input("New Email (Optional)")
    new_pin = st.text_input("New PIN (Optional)", type="password")

    if st.button("Update"):
        p = get_pin(pin)
        if p is not None:
            show(*Bank.update_user(acc_no, p, name, email, new_pin))

elif menu == "Delete Account":
    st.subheader("Delete Account")
    acc_no = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    sure = st.checkbox("I understand this cannot be undone")

    if st.button("Delete"):
        p = get_pin(pin)
        if p is None:
            pass
        elif not sure:
            st.warning("Please tick the confirmation box first")
        else:
            show(*Bank.delete_user(acc_no, p))





