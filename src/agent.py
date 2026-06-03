from .llm import get_llm
from .memory import LocalMemory

class Agent:
    def __init__(self):
        #This will start the LLM
        self.llm = get_llm()
        
        #Create a "local" memory
        self.memory = LocalMemory()
        
    def chat(self, user_input:str) -> str:
        #Conversation history
        history_text = ""
        for entry in self.memory.get_all():
            history_text += f"User: {entry['user']}\n"
            history_text += f"AI: {entry['AI']}\n"
            
        prompt = f"""
    You are a helpful AI assisstant
    
    Conversation history:
    {history_text}
    
    User: {user_input}
    AI:
    """
    
        #Calling the LLM
        response = self.llm.invoke(prompt)
        answer = response.content
        
        #Save conversation to memory
        self.memory.add(user_input, answer)
        
        return answer

        
        