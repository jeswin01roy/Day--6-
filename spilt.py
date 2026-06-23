s=input("enter a string:")
l=len(s)
st=[]
string=""
for i in s:
    if(i==" "):
        st.append(string)
        string=""
    else:
        string=string + i

st.append(string)
print(st)
