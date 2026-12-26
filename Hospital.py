import streamlit as s
import random
s.title(" 🏥  Digital Hospital Appointment")
s.write("Welcome! Hope to see you Fit ")
s.divider()

s.subheader("🤵 Patient Details ")
s.divider()
Name = s.text_input("Enter Your Name")
Age = s.number_input("Please enter you Age" , min_value=1 ,max_value=86,  step=1 )
Gender = s.radio("Gender", ["Male" , "Female" , "Prefer Not to say"])
Phone_number = s.text_input("Enter Your Phone Number")
s.divider()
s.subheader("🩺 Appointment Details")
Department = s.selectbox(" Department ", [ "","Cardiologists" , "Dermatologists" , "Neurologists" , "Oncologists" , "Dentist" , "Gynaecologist"])
Doctor = ""
if Department == "Cardiologists":
    Doctor = "Dr.Pratham S.Chabra"
elif Department == " Dermatologists":
    Doctor = "Dr.Sina Chowa"
elif Department == "Neurologists":
    Doctor = "Dr.Ashwin Sena"
elif Department == "Oncologists":
    Doctor = "Dr. Devanga Sethi"
elif Department == "Dentist":
    Doctor = "Dr. Tanishq Singhania"
elif Department == "Gynaecologist":
    Doctor = "Dr. Madhuri Chambola"
s.write("Doctor", Doctor )

s.divider()

Appointment_Date= s.date_input("Enter Todays Date")
Appointment_Time= s.selectbox("At what time" , ["9am", "10am","12pm", "3pm" , "5pm", "6pm"])

Emergency = s.radio("Emergency" , ["Yes", "No"])
Payment = s.selectbox("Payment Method ",["Cash", "Card" ,"UPI"])
describe = s.text_area("Describe Your Problem")
s.divider()

Rating = s.slider("🌟✨ Rate Our Hospital", 1,5)
s.divider()
fee = 0
if Department == "Cardiologists":
    fee = 300
elif Department == "Dermatologists":
    fee = 400
elif Department == "Neurologists ":
    fee = 430
elif Department =="Oncologists":
    fee = 430
elif Department =="Dentist":
    fee = 320
elif Department == "Gynaecologists":
    fee = 450

s.info (f"💸💰 Consultation Fee :{fee}")

s.divider()

if s.button("📰 Book Appointment"):

    if Name == ""or Phone_number=="":
        s.error ("Please Enter Patient Details Properly")
    else:

        appointment_id = random.randint(1000,9999)
        s.balloons()
        s.success("🎉 Appointement Booked Successfully!")
        s.subheader(" Appointment Recipt")
        s.write("Appointment ID", appointment_id)
        s.write("Name :", Name )
        s.write("Age :" , Age)
        s.write("Gender :", Gender)
        s.write("Phone number :", Phone_number )
        s.success(f"💸💰 Consultation Fee :{fee}")
        s.divider()
        s.subheader("😊💕THANKYOU! VISIT AGAIN ")