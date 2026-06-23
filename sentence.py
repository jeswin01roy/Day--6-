print("\t\t sentence making")
sentence=[]
finalsen=""
n= int(input("enter number of words:"))
for i in range(0,n,1):
    sentence.append(input(f"enter word {i+1}:"))
    finalsen=finalsen+" "+sentence[i]
print("the sentence is:",finalsen)