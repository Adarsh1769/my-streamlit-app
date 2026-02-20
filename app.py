import streamlit as st
import pandas as pd
import numpy as np

#Displaying text content
st.title("MY FIRST STREAMLIT APP")
st.write("Hello World")
st.text("Let's start learning Streamlit")

#creating charts using pandas and numpy
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)

#Displaying images
st.image("https://www.streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png", caption="Streamlit Logo")
st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")

# file Upload (csv)
upload_file=st.file_uploader("Upload a file",type=["csv","txt"])

if upload_file:
  df=pd.read_csv(upload_file)
  st.dataframe(df)

#taking user input
name=st.text_input("Enter your name:")
if st.button("Welcome"):
  st.success("Hello "+name+" Welcome to Streamlit")  

# text and markdown formatting 
st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("**Bold**,*Italic*,'Code',[Link](https://streamlit.io)")  
st.code("for i in range(5): print(i)",language='python')

st.text_input("What is your name? ")
st.text_area("write Something....")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("Choose a range",0,100)
st.selectbox("Select a Fruits",["Apple","Banana","Mango"])
st.multiselect("Choose Toppings",["pepperoni","extra cheese","mushrooms"])
st.radio("pick one",["option A","option B"])
st.checkbox("I agree to terms and conditions")

#MAtplotlib integration
import matplotlib.pyplot as plt

fig,ax=plt.subplots()
ax.plot([1,2,3],[1,4,9])

st.pyplot(fig)