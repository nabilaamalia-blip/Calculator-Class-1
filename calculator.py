# Streamlit Calculator
# Save this file as `app.py` and run with:
#    streamlit run app.py
# Requirements: streamlit, numpy
# Install: pip install streamlit numpy

import streamlit as st
import numpy as np
import math

st.set_page_config(page_title="Calculator — Wonu", page_icon="🧮", layout="centered")

st.title("🧮 Simple Calculator — Streamlit")
st.markdown("A small calculator with basic arithmetic and some scientific functions.")

# Initialize history in session state
if 'history' not in st.session_state:
    st.session_state.history = []

col1, col2 = st.columns([2, 1])

with col1:
    mode = st.radio("Mode", ("Basic", "Scientific"))

with col2:
    clear = st.button("Clear history")
    if clear:
        st.session_state.history = []

st.divider()

# Input fields
if mode == "Basic":
    a = st.number_input("First number (a)", value=0.0, format="%f")
    b = st.number_input("Second number (b)", value=0.0, format="%f")
    op = st.selectbox("Operation", ["+ (add)", "- (subtract)", "* (multiply)", "/ (divide)", "% (mod)", "^ (power)"])
else:
    # Scientific mode: allow unary and binary
    st.write("Two-number operations or one-number (use b = 0 if unused)")
    a = st.number_input("First number (a)", value=0.0, format="%f")
    b = st.number_input("Second number (b)", value=0.0, format="%f")
    op = st.selectbox("Operation", [
        "+ (add)", "- (subtract)", "* (multiply)", "/ (divide)", "% (mod)", "^ (power)",
        "sqrt(a)", "sin(a)", "cos(a)", "tan(a)", "log(a)", "ln(a)", "abs(a)", "factorial(a)"
    ])

# Compute button
if st.button("Compute"):
    try:
        result = None
        if op.startswith("+"):
            result = a + b
        elif op.startswith("-"):
            result = a - b
        elif op.startswith("*"):
            result = a * b
        elif op.startswith("/"):
            if b == 0:
                raise ZeroDivisionError("Division by zero")
            result = a / b
        elif op.startswith("%"):
            result = a % b
        elif op.startswith("^"):
            result = a ** b
        elif op == "sqrt(a)":
            if a < 0:
                raise ValueError("sqrt of negative")
            result = math.sqrt(a)
        elif op == "sin(a)":
            result = math.sin(a)
        elif op == "cos(a)":
            result = math.cos(a)
        elif op == "tan(a)":
            result = math.tan(a)
        elif op == "log(a)":
            # base-10 log
            if a <= 0:
                raise ValueError("log undefined for <= 0")
            result = math.log10(a)
        elif op == "ln(a)":
            if a <= 0:
                raise ValueError("ln undefined for <= 0")
            result = math.log(a)
        elif op == "abs(a)":
            result = abs(a)
        elif op == "factorial(a)":
            if a < 0 or int(a) != a:
                raise ValueError("factorial requires non-negative integer")
            result = math.factorial(int(a))
        else:
            raise ValueError("Unknown operation")

        st.success(f"Result: **{result}**")
        # save to history
        record = f"{a} {op} {b} = {result}" if op not in ("sqrt(a)", "sin(a)", "cos(a)", "tan(a)", "log(a)", "ln(a)", "abs(a)", "factorial(a)") else f"{op}({a}) = {result}"
        st.session_state.history.insert(0, record)
    except Exception as e:
        st.error(f"Error: {e}")

st.divider()

st.subheader("History")
if st.session_state.history:
    for i, item in enumerate(st.session_state.history[:20], start=1):
        st.write(f"{i}. {item}")
else:
    st.write("No calculations yet.")

st.caption("Tip: for trig functions the input is in radians. Use math.radians() externally if you prefer degrees.")
