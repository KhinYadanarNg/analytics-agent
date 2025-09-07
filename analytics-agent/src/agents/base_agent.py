class BaseAgent:
    def __init__(self):
        self.name = self.__class__.__name__

    def process_prompt(self, prompt):
        raise NotImplementedError("Subclasses must implement this method.")

    def get_status(self):
        return {"agent": self.name, "status": "active"}