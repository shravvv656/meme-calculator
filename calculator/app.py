import streamlit as st

st.title("🚀 Basic Fun Calculator")
st.write("Enter numbers and operation (+, -, *, /).")

col1, col2 = st.columns(2)
num1 = col1.number_input("Number 1")
op = col2.selectbox("Operation", ["+", "-", "*", "/"])
num2 = st.number_input("Number 2")

if st.button("Calculate!"):
    try:
        if op == "+": result = num1 + num2
        elif op == "-": result = num1 - num2
        elif op == "*": result = num1 * num2
        elif op == "/": result = num1 / num2 if num2 != 0 else "Error: Divide by zero!"
        else: result = "Invalid op"
        
        st.success(f"Result: **{result}**")
        
        # Simple history (session state)
        if 'history' not in st.session_state:
            st.session_state.history = []
        st.session_state.history.append(f"{num1} {op} {num2} = {result}")
        st.subheader("History")
        for h in st.session_state.history[-5:]:
            st.write(h)
            
    except Exception as e:
        st.error(f"Error: {e}")

# Meme twist teaser (expand later)
if st.button("420 Meme? 😎"):
    st.balloons()
    st.write("Party detected! 🚀 Add GIF API next.")
