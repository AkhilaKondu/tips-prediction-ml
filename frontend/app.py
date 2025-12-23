import streamlit as st # to create the web app
import pandas as pd # to handle dataframes
import requests # tom make api calls

st.title("Tip Prediction App") # title of the app
st.write("Please enter the Details to get tip amount") 

#inout data

total_bill=st.number_input("Total Bill Amount,min_value=0.0")
sex=st.selectbox("Sex",options=['Male','Female'])
smoker=st.selectbox("Smoker",options=['Yes','No'])
day=st.selectbox("Day",options=['thur','Fri','sat','Sun'])
time=st.selectbox("Time",options=['Lunch','Dinner'])
size=st.number_input("Size of the party",min_value=1,max_value=10)

if st.button("Predict"):
    #prepare the data to send to backend
    input_data={
        'total_bill':total_bill,
        'sex':sex,
        'smoker':smoker,
        'day':day,
        'time':time,
        'size':size
    }
    response=requests.post("http://127.0.0.1:5000/predict",json=input_data) # make the api calls
    if response.status_code==200:
        prediction=response.json().get('prediction') # get the predicated tip amount from the
        st.write('The Tip value is',prediction) # display the predicted tip amount
    else:
        st.write("Error in prediction")