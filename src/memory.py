
class LocalMemory:
    def __init__(self):
        #Conversation hstory
        self.history = []
        
    def add(self, user_message: str, ai_message:str):
        #Save a single user to AI exchange
        self.history.append({
            "user": user_message,
            "ai": ai_message
        })

    def get_all(self):
        #Return complete conversation history
        return self.history


