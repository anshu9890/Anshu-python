import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.title("streamlit app of vgu")
st.text("welcome to our dashboard")
st.header("i am a header")
st.write("you can write",10+5)

name=st.text_input("Enter your name :")
age=st.number_input("Enter your age :")
st.write("your name is :",name,"your age is :",age)
st.selectbox("Enter your choice :",["BCA","BTECH","MCA"])
if st.button("Click ME"):
    st.success("Clicked button")
file=st.file_uploader("upload your file")
if file:
    content=file.read()
    st.write("File uploaded successfully !!!")

data={"Name": ["TOM","JACK","POP","HARRY"],"MARKS":[10,20,20,20]}
df=pd.DataFrame(data)

st.dataframe(df)

data=pd.DataFrame({
    "Marks":[10,20,20,20]
})
st.line_chart(data)
st.bar_chart(data)

subject=["PYTHON","C++","JAVA"]
marks=[20,10,5]

fig,ax=plt.subplots()
ax.pie(marks,labels=subject,autopct='%1.1f%%')
st.pyplot(fig)