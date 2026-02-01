"""
Discussion orchestration module.
Manages the flow of conversation between multiple AI participants.
"""

import ollama
from models import AIParticipant, create_participants
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown


console = Console()


class DiscussionManager:
    """Orchestrates discussions between AI participants."""
    
    def __init__(self, num_rounds: int = 2):
        self.participants = create_participants()
        self.num_rounds = num_rounds
        self.discussion_history = []
    
    def run_discussion(self, question: str) -> str:
        """
        Run a full discussion on the given question.
        Returns the final consensus answer.
        """
        console.print()
        console.print(Panel(
            f"[bold cyan]Question:[/bold cyan] {question}",
            title="🎯 Discussion Topic",
            border_style="cyan"
        ))
        console.print()
        
        # Round 1: Initial responses
        self._run_initial_round(question)
        
        # Discussion rounds
        for round_num in range(1, self.num_rounds + 1):
            self._run_discussion_round(question, round_num)
        
        # Generate final consensus
        return self._generate_consensus(question)
    
    def _run_initial_round(self, question: str):
        """Get initial responses from all participants."""
        console.print("[bold yellow]━━━ Round 1: Initial Thoughts ━━━[/bold yellow]")
        console.print()
        
        for participant in self.participants:
            console.print(f"[dim]Waiting for {participant.emoji} {participant.name}...[/dim]")
            
            response = participant.respond(question)
            
            self.discussion_history.append({
                "round": 1,
                "participant": participant.name,
                "response": response
            })
            
            console.print(Panel(
                Markdown(response),
                title=f"{participant.emoji} {participant.name}",
                border_style="blue"
            ))
            console.print()
    
    def _run_discussion_round(self, question: str, round_num: int):
        """Run a discussion round where AIs respond to each other."""
        console.print(f"[bold yellow]━━━ Round {round_num + 1}: Discussion ━━━[/bold yellow]")
        console.print()
        
        for participant in self.participants:
            # Build context from other participants' latest responses
            context = self._build_context(participant.name)
            
            console.print(f"[dim]Waiting for {participant.emoji} {participant.name} to respond...[/dim]")
            
            discussion_prompt = f"""
The original question was: {question}

Based on what others have said, please:
1. Acknowledge any points you agree with
2. Respectfully note any disagreements
3. Add any new insights or refinements to your position
"""
            
            response = participant.respond(discussion_prompt, context)
            
            self.discussion_history.append({
                "round": round_num + 1,
                "participant": participant.name,
                "response": response
            })
            
            console.print(Panel(
                Markdown(response),
                title=f"{participant.emoji} {participant.name}",
                border_style="green"
            ))
            console.print()
    
    def _build_context(self, exclude_participant: str) -> str:
        """Build context string from other participants' responses."""
        context_parts = []
        
        # Get the most recent response from each other participant
        for participant in self.participants:
            if participant.name != exclude_participant:
                # Find their most recent response
                for entry in reversed(self.discussion_history):
                    if entry["participant"] == participant.name:
                        context_parts.append(
                            f"**{participant.name}** said:\n{entry['response']}"
                        )
                        break
        
        return "\n\n---\n\n".join(context_parts)
    
    def _generate_consensus(self, question: str) -> str:
        """Generate a final consensus answer based on the discussion."""
        console.print("[bold magenta]━━━ Generating Final Consensus ━━━[/bold magenta]")
        console.print()
        
        # Compile all discussion points
        all_responses = "\n\n---\n\n".join([
            f"**{entry['participant']}** (Round {entry['round']}):\n{entry['response']}"
            for entry in self.discussion_history
        ])
        
        consensus_prompt = f"""You are a neutral moderator synthesizing a discussion between three AI assistants (Claude, ChatGPT, and Gemini).

Original Question: {question}

Here is the full discussion:
{all_responses}

Please provide a FINAL CONSENSUS ANSWER that:
1. Synthesizes the key points of agreement
2. Acknowledges any areas where the AIs disagreed
3. Provides a clear, actionable answer to the original question
4. Is concise but comprehensive (3-4 paragraphs max)

Start with "Based on our discussion..." and provide the unified answer."""

        try:
            response = ollama.chat(
                model="llama3",  # Use llama3 as the moderator
                messages=[
                    {"role": "system", "content": "You are a neutral discussion moderator who synthesizes multiple AI perspectives into a unified answer."},
                    {"role": "user", "content": consensus_prompt}
                ],
                options={"temperature": 0.5}
            )
            consensus = response['message']['content']
        except Exception as e:
            consensus = f"Error generating consensus: {str(e)}"
        
        console.print(Panel(
            Markdown(consensus),
            title="✨ Final Consensus Answer",
            border_style="magenta"
        ))
        
        return consensus
