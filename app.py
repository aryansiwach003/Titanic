import pickle
import pandas as pd
import streamlit as st

model=pickle.load(open('model.pkl','rb'))

st.title('Titanic Survival Predictor')

age=st.number_input('Enter the Age:',min_value=10,max_value=100,step=1)
p_class=st.number_input('Enter the PClass:',min_value=1, max_value=3, step=1)
fare=st.number_input('Enter the Fare:',min_value=10.0,max_value=500.0,step=0.1)
gender=st.selectbox('Selected Gender', ('male','female'))

if st.button('Predict'):
    data=pd.DataFrame({
        'Age': [age],
        'Pclass': [p_class],
        'Fare': [fare],
        'Sex': [gender]
    })
    result = model.predict(data)

    if result[0]==1:
        st.success('This Passenger is likely to be Survived')
    else:
        st.error('This Passenger is likely to be Dead')





