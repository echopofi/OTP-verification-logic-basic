import random
import smtplib
from email.message import EmailMessage

otp = ""
for i in range(6):
    otp += str(random.randint(0,9))
#print(otp)

server = smtplib.SMTP("smtp.gmail.com", 587) #email provider and email port
server.starttls()
server.login("bosspofii@gmail.com", "qmnk bmgz jppt biiy")

from_mail = "bosspofii@gmail.com"
to_mail = input("Enter your email: ")

msg = EmailMessage()
msg['Subject'] = "OTP Verification"
msg['From'] = from_mail
msg['To'] = to_mail 

msg.set_content("Your OTP is:" + otp)
server.send_message(msg)
print("Email sent") 

user_otp = input("Enter OTP: ")
if user_otp == otp:
    print("OTP Verified")
else:
    print("Invalid Login")

