print("WELCOME TO CHATBOT!!!!")
#to start conversation
while True:
    user_input = input("you:")
    #rule based responses using if-elif
    if user_input.lower() in ["hi!"]:
        print("chatbot:hello")

    elif user_input.lower() in ["tell me about programming languages"]:
        print("chatbot:They are instructions for computers.")

    elif user_input.lower() in ["which are comman programming languages"]:
        print("chatbot:Python, Java, and JavaScript.")

    elif user_input.lower() in ["tell me about yourself"]:
        print("chatbot:I am a simple rule based chatbot.")

    elif user_input.lower() in ["what is an ai"]:
        print("chatbot:AI stands for Artificial Intelligence, a field of computer science capable of performing tasks.")

    elif user_input.lower() in ["what is gemini"]:
        print("chatbot:The gemini family of models is a specific type of AI.")

    elif user_input.lower() in ["which to programming language learn first"]:
        print("chatbot:Depends on your goal.")

    elif user_input.lower() in ["tell me your work"]:
        print("chatbot:I'm chatbot helper to provide information.")

    elif user_input.lower() in ["what is python"]:
        print("chatbot:python is a high level, general purpose programming language")
        
    elif user_input.lower() in ["thanks!"]:
        print("chatbot:You're welcome!")
    
    else:
        print("sorry!,I can't response.")
