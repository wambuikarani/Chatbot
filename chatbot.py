# import 
from nltk.chat.util import Chat,reflections

# define patterns and responses
patterns=[
    (r'hi|hello|hey' ,["hi","hello too","Hey there"]),
    (r"bye|goodbye",["Have a safe journey","see you","Goodbye","Drive safely"]),
    (r'how are you',["i am doing fine","i am not feeling well","i am doing great,how about you"]),
    (r"(.*)color(.*)",["blue","black","white","pink","orange"]),
    (r"(.*)(course|programme)(.*)",["software development","nursing","engineering"]),
    (r"(.*)android(.*)",["samsung","oppo","tecno","vivo"]),
    (r"(.*)full stack(.*)",["Full stack development involves both front-end and back-end skills.",
    "Are you interested in learning full stack development?",
    "Full stack developers work with databases, servers, and user interfaces."]),
   (r"(.*)mobile\s?apps(.*)|(.*)applications(.*)",["Mobile apps are software designed to run on smartphones and tablets. Are you interested in learning how to make one?",
    "Applications can be for mobile or desktop. Do you want to know more about developing them?",
    "There are many types of mobile apps, like games, social media, or productivity apps."]),
    (r"(.*)",["i did not understand that","can you kindly clarify your statement","Sorry, I didn't get that. Could you try asking differently?", "I didn’t quite catch that. Could you say it again?"]),

  

]

    # create chatbot
Chatbot = Chat(patterns,reflections)


# Main interaction loop
print("chatbot:Welcome,How can i assist you today?(type 'exit' to quit)")

while True:
    # create a user variable for user input
    # make sure everything is in lower case
    user_input=input("you :").lower()

    # quit if user tyes exit
    if user_input=="exit":
        print("chatbot:Thankyou for your time and always feel free to ask me anything.Goodbye!")

        break   
    print("chatbot:",Chatbot.respond(user_input))
