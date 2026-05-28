import os
import google.generativeai as genai

# Configure the AI Agent
# Ensure you have set your GEMINI_API_KEY environment variable
API_KEY = os.environ.get("GEMINI_API_KEY")

if not API_KEY:
    print("Error: Please set your GEMINI_API_KEY environment variable.")
    exit()

genai.configure(api_key=API_KEY)

class LearningTutorAgent:
    def __init__(self):
        # Initialize the AI model
        self.model = genai.GenerativeModel('gemini-3.5-flash')
        self.system_prompt = (
            "You are an expert personalized learning tutor. "
            "Your goal is to help students break down complex topics into highly "
            "actionable, day-by-day study schedules. Keep instructions clear and concise."
        )

    def process_request(self, topic, days):
        print(f"\n[Agent] Thinking... Analyzing the topic: '{topic}' for a {days}-day plan...\n")
        
        # Combine the system prompt with the user's specific task
        prompt = f"{self.system_prompt}\n\nTask: Create a structured {days}-day study plan for the topic: '{topic}'."
        
        try:
            # Generate the response
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"[Agent Error] I encountered an issue: {e}"

if __name__ == "__main__":
    print("========================================")
    print("   Personalized Learning Tutor Agent    ")
    print("========================================")
    
    user_topic = input("What complex topic do you need to study? ")
    user_days = input("How many days do you have to study it? ")
    
    agent = LearningTutorAgent()
    schedule = agent.process_request(user_topic, user_days)
    
    print("----------------------------------------")
    print("📝 YOUR PERSONALIZED STUDY PLAN:")
    print("----------------------------------------")
    print(schedule)
    print("----------------------------------------")