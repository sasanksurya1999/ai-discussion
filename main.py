#!/usr/bin/env python3
"""
AI Discussion App - Multi-Model Consensus System

An application where multiple AI models (simulating Claude, ChatGPT, and Gemini)
discuss a question and provide a unified final answer.
"""

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich import print as rprint
from discussion import DiscussionManager


console = Console()


def print_banner():
    """Print the application banner."""
    banner = """
 █████╗ ██╗    ██████╗ ██╗███████╗ ██████╗██╗   ██╗███████╗███████╗██╗ ██████╗ ███╗   ██╗
██╔══██╗██║    ██╔══██╗██║██╔════╝██╔════╝██║   ██║██╔════╝██╔════╝██║██╔═══██╗████╗  ██║
███████║██║    ██║  ██║██║███████╗██║     ██║   ██║███████╗███████╗██║██║   ██║██╔██╗ ██║
██╔══██║██║    ██║  ██║██║╚════██║██║     ██║   ██║╚════██║╚════██║██║██║   ██║██║╚██╗██║
██║  ██║██║    ██████╔╝██║███████║╚██████╗╚██████╔╝███████║███████║██║╚██████╔╝██║ ╚████║
╚═╝  ╚═╝╚═╝    ╚═════╝ ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚══════╝╚══════╝╚═╝ ╚═════╝ ╚═╝  ╚═══╝
    """
    console.print(banner, style="bold cyan")
    console.print(Panel(
        "[bold]🤖 Claude[/bold] (llama3) • [bold]🤖 ChatGPT[/bold] (mistral) • [bold]🤖 Gemini[/bold] (phi3)\n\n"
        "Ask a question and watch three AI models discuss it and reach a consensus!",
        title="Multi-AI Discussion System",
        border_style="bright_blue"
    ))
    console.print()


def main():
    """Main application entry point."""
    print_banner()
    
    # Create discussion manager with 2 discussion rounds
    manager = DiscussionManager(num_rounds=2)
    
    while True:
        try:
            # Get question from user
            question = Prompt.ask(
                "\n[bold green]Your question[/bold green]",
                default="exit"
            )
            
            if question.lower() in ['exit', 'quit', 'q']:
                console.print("\n[yellow]Thanks for using AI Discussion! Goodbye! 👋[/yellow]\n")
                break
            
            if not question.strip():
                console.print("[red]Please enter a valid question.[/red]")
                continue
            
            # Run the discussion
            manager.run_discussion(question)
            
            # Reset for next question
            manager = DiscussionManager(num_rounds=2)
            
            console.print("\n" + "═" * 60 + "\n")
            
        except KeyboardInterrupt:
            console.print("\n\n[yellow]Interrupted. Goodbye! 👋[/yellow]\n")
            break
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]\n")


if __name__ == "__main__":
    main()
