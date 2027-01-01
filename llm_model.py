from langchain.chat_models import init_chat_model

class llm_model:
    def __init__(self, 
                 model_name: str = "qwen/qwen3.8-27b", 
                 model_provider: str = "groq", 
                 reasoning_effort: str = "none", 
                 temperature: float = 0):
        
        self.model_name = model_name
        self.model_provider = model_provider
        self.reasoning_effort = reasoning_effort
        self.temperature = temperature
        self.model = init_chat_model(model=self.model_name, 
                                     model_provider=self.model_provider, 
                                     reasoning_effort=self.reasoning_effort, 
                                     temperature=self.temperature)

    def get_model(self):
        return self.model