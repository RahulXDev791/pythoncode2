light=str(input("enter lights colour name:"))
#ese bhi man sakte h ki light="green"
if (light == "red"):
    print("stop the car")
elif (light == "yellow"):    #aagr if shi ni h toh elif uski jagh le lega
    print("wait plz")
elif (light == "green"):   #agr if and elif me se koi bhishi nhi h to else uski jagh le lega
    print("go")
else:
    print("try another colour")