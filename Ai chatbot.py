# Personal chat assistant 

import datetime
import time

name = input("Enter your name : ")
presenthour = datetime.datetime.now().hour
if 5 <= presenthour <=11:
    print("Good morning , ", name)
elif 11<= presenthour <=17:
    print("Good afternoon , ", name)
elif 17 <= presenthour <=20:
    print("Good evening , ", name)
else:
    print("Good night , ", name)


print("Welcome to rule based chatbot")
print("How can i help you ")

# chatbot memory creation  [Dictionary for responses]

responses = {
"hello":"hi, Welcome , how can i helo you ",
"how are you": "i am very fine , thank you",
"who are you": "i am smart ai chatbot ",
"who made you":"i have made by diljan baloch by using python code ",
"motivate me":"Keep going . Every bug of your project makes you better developer",
"happy":"great to hear that ",
"what is python":"Python is a high-level, interpreted programming language known for its simple syntax and readability.",
"what is function":"A function is a reusable block of code that performs a specific task."

}

# Function to get response of chatbot 

def getresponseBot(UserQuestion):
    UserQuestion = UserQuestion.lower()
    for eachkey in responses:
        if eachkey in UserQuestion:
            return responses[eachkey]
        
    return " i am not able tell that yet , i am in learning mode "

# taking input from user 

while True:

    userinput = input("Please ask me your question : ")
    reply = getresponseBot(userinput)
    print("Bot response : ", reply)
    if "bye" in userinput.lower():
        break
