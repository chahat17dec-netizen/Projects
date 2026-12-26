import streamlit as s
s.title("➕➖➗Calculator")
s.write("The right calculations are done here!")
s.divider()

Number_1 , Number_2 = s.columns(2)
with Number_1 :
    Number_1 = s.number_input("Please enter your first number")
with Number_2:
    Number_2 = s.number_input("Please enter your second number")
s.divider()

operation = s.selectbox("Choose an operation",["","Power","Addition","Subtraction","Division","Multiplication"])
s.divider()

if s.button("Calculate"):
    if operation == "Additon":
        result = Number_1 + Number_2
    elif operation == "Subtraction":
        result = Number_1 - Number_2
    elif operation == "Division":
        if Number_2 == 0:
            s.error("Cannot Divide by zero")
            s.stop()
        else:
            result = Number_1 // Number_2
    elif operation == "Multiplication":
        result = Number_1 * Number_2
    elif operation == "Power":
        result = Number_1 ** Number_2
    s.success("Calculation Complete")
    s.subheader("Result")
    s.write(f"**{operation}**")
    s.write(f"Answer : **{result:2f}**")
    s.balloons()