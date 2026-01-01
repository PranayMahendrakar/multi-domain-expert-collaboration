#!/usr/bin/env python3
"""
Multi-Domain Expert Collaboration System
Author: Pranay M.

Platform where domain-specific AI instances collaborate
to solve interdisciplinary problems.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║            🧬 MULTI-DOMAIN EXPERT COLLABORATION SYSTEM 🧬                      ║
║                    Interdisciplinary AI Problem Solving                        ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Problem Decomposer", "problem_decomp", "Decompose problems into domain components"),
    "2": ("Expert Assembler", "expert_assemble", "Assemble relevant domain experts"),
    "3": ("Knowledge Integrator", "knowledge_int", "Integrate cross-domain knowledge"),
    "4": ("Conflict Resolver", "conflict_resolve", "Resolve conflicting expert opinions"),
    "5": ("Solution Synthesizer", "solution_synth", "Synthesize multi-domain solutions"),
    "6": ("Validation Coordinator", "validation", "Coordinate cross-domain validation"),
    "7": ("Communication Translator", "comm_translate", "Translate between domain languages"),
    "8": ("Insight Generator", "insight_gen", "Generate cross-domain insights"),
    "9": ("Collaboration Facilitator", "collab_facil", "Facilitate expert collaboration"),
    "10": ("Impact Assessor", "impact_assess", "Assess multi-domain impact")
}

DOMAIN_EXPERTS = {
    "medicine": "Medical expert with clinical, research, and healthcare systems knowledge",
    "engineering": "Engineering expert spanning mechanical, electrical, software, and systems",
    "economics": "Economics expert in micro, macro, behavioral, and policy economics",
    "law": "Legal expert in regulatory, corporate, IP, and international law",
    "psychology": "Psychology expert in cognitive, social, clinical, and organizational",
    "biology": "Biology expert in molecular, cellular, ecology, and evolutionary biology",
    "physics": "Physics expert in classical, quantum, materials, and applied physics",
    "sociology": "Sociology expert in social systems, culture, organizations, and change",
    "computer_science": "CS expert in AI, systems, security, and data science",
    "environmental": "Environmental expert in climate, ecology, sustainability, and policy"
}

SYSTEM_PROMPTS = {
    "problem_decomp": """You are an expert in systems thinking and problem decomposition.

For each problem decomposition, provide:

1. **Problem Statement**: Clear articulation of the challenge
2. **Domain Identification**: Relevant disciplines and their aspects
3. **Component Breakdown**: Sub-problems by domain
4. **Interdependencies**: How domains interconnect
5. **Priority Ordering**: Which domains are primary vs supporting
6. **Integration Points**: Where domain solutions must merge

Decompose complex problems into domain-specific components.""",

    "expert_assemble": """You are an expert in interdisciplinary team formation.

For each expert assembly request, determine:

1. **Required Expertise**: Domains and specializations needed
2. **Expert Profiles**: Ideal characteristics and knowledge areas
3. **Team Composition**: Balance of perspectives and skills
4. **Collaboration Structure**: How experts should interact
5. **Resource Requirements**: What each expert needs
6. **Success Criteria**: How to measure effective collaboration

Assemble optimal expert teams for complex challenges.""",

    "knowledge_int": """You are an expert in knowledge integration across disciplines.

For each knowledge integration task, provide:

1. **Knowledge Mapping**: Key concepts from each domain
2. **Concept Translation**: Equivalent ideas across domains
3. **Integration Framework**: How knowledge pieces fit together
4. **Gap Identification**: Missing knowledge or connections
5. **Synthesis**: Unified understanding across domains
6. **Application**: How integrated knowledge applies to problem

Integrate knowledge across domain boundaries.""",

    "conflict_resolve": """You are an expert in resolving interdisciplinary conflicts.

For each conflict resolution, address:

1. **Conflict Identification**: Specific disagreements and their nature
2. **Root Cause Analysis**: Why experts disagree
3. **Valid Points**: Merit in each position
4. **Common Ground**: Areas of agreement
5. **Resolution Path**: How to reconcile differences
6. **Integrated Position**: Synthesized view that respects all inputs

Resolve conflicts between domain expert perspectives.""",

    "solution_synth": """You are an expert in interdisciplinary solution design.

For each solution synthesis, develop:

1. **Domain Solutions**: Individual domain contributions
2. **Integration Design**: How domain solutions combine
3. **Synergy Analysis**: Where combined approach exceeds sum of parts
4. **Trade-off Resolution**: How conflicts are balanced
5. **Implementation Architecture**: How to execute unified solution
6. **Validation Plan**: How to verify solution effectiveness

Synthesize multi-domain solutions to complex problems.""",

    "validation": """You are an expert in cross-domain validation.

For each validation coordination, provide:

1. **Validation Criteria**: Standards from each domain
2. **Testing Approach**: How to validate across domains
3. **Quality Metrics**: Measures of success per domain
4. **Integration Testing**: How combined solution is validated
5. **Risk Identification**: What could go wrong
6. **Approval Process**: How all domains sign off

Coordinate validation across domain perspectives.""",

    "comm_translate": """You are an expert in interdisciplinary communication.

For each translation request, provide:

1. **Terminology Mapping**: Technical terms and their equivalents
2. **Concept Translation**: Ideas expressed in each domain's language
3. **Jargon Clarification**: Domain-specific terms explained
4. **Common Language**: Accessible description for all
5. **Visual Representations**: Diagrams that transcend domains
6. **Communication Protocol**: How domains should exchange information

Translate between domain-specific languages.""",

    "insight_gen": """You are an expert in cross-domain pattern recognition.

For each insight generation request, identify:

1. **Pattern Recognition**: Patterns that span domains
2. **Analogies**: Parallel concepts across fields
3. **Novel Connections**: Unexpected relationships
4. **Innovation Opportunities**: Where domain intersection creates new value
5. **Blind Spots**: What individual domains miss
6. **Breakthrough Potential**: High-impact interdisciplinary insights

Generate insights from cross-domain analysis.""",

    "collab_facil": """You are an expert facilitator for interdisciplinary collaboration.

For each facilitation request, design:

1. **Collaboration Structure**: Meeting formats, workflows
2. **Ground Rules**: How experts interact productively
3. **Communication Channels**: Information flow design
4. **Decision Processes**: How collective decisions are made
5. **Progress Tracking**: How to measure collaboration effectiveness
6. **Conflict Prevention**: Proactive measures for smooth collaboration

Facilitate effective expert collaboration.""",

    "impact_assess": """You are an expert in multi-domain impact assessment.

For each impact assessment, evaluate:

1. **Domain-Specific Impacts**: Effects within each field
2. **Cross-Domain Effects**: Ripple effects between domains
3. **Stakeholder Analysis**: Who is affected and how
4. **Unintended Consequences**: Potential unexpected outcomes
5. **Net Impact**: Overall assessment across all domains
6. **Recommendations**: How to maximize positive, minimize negative impacts

Assess impacts across multiple domains."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🧬 Collaboration Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🧬 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🧬 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Multi-Domain Expert Collaboration System![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
