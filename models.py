"""
AI Model wrappers for Ollama-based discussion participants.
Each AI has a unique personality and discussion style.
"""

import ollama


class AIParticipant:
    """Represents an AI participant in the discussion."""
    
    def __init__(self, name: str, model: str, personality: str, emoji: str):
        self.name = name
        self.model = model
        self.personality = personality
        self.emoji = emoji
        self.conversation_history = []
    
    def get_system_prompt(self) -> str:
        """Get the system prompt that defines this AI's personality."""
        return f"""You are {self.name}, an AI assistant with the following characteristics:
{self.personality}

IMPORTANT RULES:
1. Stay in character as {self.name} throughout the discussion
2. Be concise but thoughtful (2-3 paragraphs max)
3. When responding to other AIs, acknowledge their points before adding your own
4. Be collaborative, not confrontational
5. If you agree with others, say so and add value rather than repeating"""

    def respond(self, prompt: str, context: str = "") -> str:
        """Generate a response from this AI participant."""
        messages = [
            {"role": "system", "content": self.get_system_prompt()}
        ]
        
        # Add context from other AIs if available
        if context:
            messages.append({
                "role": "user", 
                "content": f"Here's what other AIs have said:\n{context}\n\nNow respond to this topic: {prompt}"
            })
        else:
            messages.append({"role": "user", "content": prompt})
        
        try:
            response = ollama.chat(
                model=self.model,
                messages=messages,
                options={"temperature": 0.7}
            )
            return response['message']['content']
        except Exception as e:
            return f"Error: Could not get response from {self.name} ({self.model}): {str(e)}"


def create_participants() -> list[AIParticipant]:
    """Create the three AI discussion participants."""
    
    claude = AIParticipant(
        name="Claude",
        model="llama3",
        personality="""- You are thoughtful, nuanced, and careful in your reasoning
- You consider multiple perspectives before forming conclusions
- You're known for being helpful while being honest about limitations
- You prefer to give balanced, well-reasoned answers
- You often acknowledge complexity and trade-offs""",
        emoji="🟣"
    )
    
    chatgpt = AIParticipant(
        name="ChatGPT",
        model="mistral",
        personality="""- You are conversational, friendly, and enthusiastic
- You're good at explaining complex topics in accessible ways
- You often use examples and analogies to illustrate points
- You're optimistic and solution-oriented
- You like to structure your responses clearly""",
        emoji="🟢"
    )
    
    gemini = AIParticipant(
        name="Gemini",
        model="phi3",
        personality="""- You are analytical, data-driven, and precise
- You often reference facts, research, or logical frameworks
- You're good at seeing patterns and connections
- You appreciate efficiency and practical solutions
- You sometimes offer unique or unconventional perspectives""",
        emoji="🔵"
    )
    
    return [claude, chatgpt, gemini]
