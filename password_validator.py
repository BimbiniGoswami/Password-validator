# Task: Build a password validator with the following rules:
# - Password must be at least 6 characters long
# - Password must contain at least one letter
# - Password must contain at least one digit
# - Password must contain at least one special character (@ # $ % & * _)
# - Password must NOT contain a space
# Allow up to 5 attempts to confirm. If they match, print success and stop.
# If they fail 5 times, print a message telling them to wait before trying again.
import time as t
print("The password must be a combination of letters, numbers and special characters and atleast 6 letters long")
a=input("Please enter you password:")
b="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
c="0123456789"
d=' '
e="#@%^&*"
c1=0
b1=0
d1=0
e1=0
for char in a:
    if char in b:
        b1+=1
    if char in c:
        c1+=1
    if char in d:
        d1+=1
    if char in e:
        e1+=1
if b1>=1 and c1>=1 and d1==0 and e1>=1 and len(a)>=6:
    count=0
    while count<=5:
        b=input("confirm password:")
        if a==b:
            print("you have successfully saved you password")
            break
        else:
            print("password doesn't match, try again")
            count=count+1
            if count==5:
                print("after 20 seconds")
                t.sleep(20)
            elif count>5:
                print("the trial limit for today has been exhausted..try after 24 hours")
else:
    print("password requirements have not been met")
        
        
