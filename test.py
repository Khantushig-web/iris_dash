import streamlit as st
from joblib import load

st.title('🌸Iris flower predictor')
st.write('Write your measurements')

col1, col2 = st.columns(2)

with col1:
    st.header("Sepal Measurements")
    sepal_length = st.number_input("Sepal Length (cm)") 
    sepal_width = st.number_input("Sepal Width (cm)")

with col2:
    st.header("Petal Measurements")
    petal_length = st.number_input("Petal Length (cm)")
    petal_width = st.number_input("Petal Width")

col_left, col_center, col_right = st.columns([2, 2.2, 1])

with col_center:
    predict_button = st.button(" Predict Flower Type")

model = load('data/iris_model.joblib')
if predict_button:
    with col_center:
        input_data = [[sepal_length, sepal_width, petal_length, petal_width]]
        
        prediction = model.predict(input_data)
        predicted_class = prediction[0]
        
        flower_types = {
            0: ("Iris Setosa", "images/iris_setosa.png"),
            1: ("Iris Versicolour", "images/iris_versicolor.png"),
            2: ("Iris Virginica", "images/iris_virginica.png")
        }
        
        flower_name, image_path = flower_types[predicted_class]

        st.success(f"Predicted: **{flower_name}**")
        st.image(image_path)
        