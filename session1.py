import streamlit as st
st.title("password validation and encryption")
password=st.text_input("enter the password",type="password")
if st.button("Validate and Encrypt"):
    if password=="":
        st.warning("please enter password")
    elif len(password)<=8:
        st.error("password must be atleast 8 char")
    elif password[4] not in "12345":
        st.error("password must have a digit from 1 to 5 at 5th position")
    elif not password.isalnum():
        st.error("must contain alphabet and numeric ")
    else:
        has_upper=any ((i.isupper) for i in password) 
        has_lower=any((i.islower) for i in password)  

    if not (has_upper and has_lower):
            st.error("must contain 1 upper and 1 lower")
    else: 
         encrypted_password=password.replace("A","@")
         encrypted_password=password.replace("B","1")
         encrypted_password=password.replace("c","2")
         st.success("Thank you for entering valid password\n")
         st.write("The encrypted password")
         st.code("encrypted password")


          
