import streamlit as st
import requests


st.title("WEATHER APP")
st.write("Temperature in Celsius:")

API_KEY = "48fc63b9ce84d51354f3d1d12f08421b"
city = st.text_input("Enter city name:")

url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
response = requests.get(url)
data = response.json()


if st.button("Temperature"):
  if data["cod"] != 200:
    st.error("City not found. Please enter a valid city name.")
  else:
    st.metric(label="Temperature", value=f"{data['main']['temp']} °C")

if st.button("Weather"):
    if data["cod"] != 200:
        st.error("City not found. Please enter a valid city name.")
    else:
        st.metric(label="Weather", value=f"{data['weather'][0]['description']}".upper())
if st.button("Humidity"):
   if data["cod"] != 200:
    st.error("City not found. Please enter a valid city name.")
   else:
    st.metric(label="Humidity", value=f"{data['main']['humidity']} %")


   