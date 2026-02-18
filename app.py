import streamlit as st
import numpy as np
from model import train

# Title
st.title("Simple Linear Regression Model")

# Train the model
model = train()
st.sidebar.header("Input Features")
input_values = st.sidebar.slider("Select value of x", 1, 10, 1)

input_array = np.array([[input_values]])
predictions = predicted_value = model.predict(input_array)

st.write(f"Input value for x = {input_values}: \nPredicted value :{predictions[0]:.2f}")
