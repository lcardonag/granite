import json
import re
from time import sleep
from typing import Any

from rich.console import Console, Group
from rich.spinner import Spinner
from rich.panel import Panel
from rich.text import Text
from rich.prompt import Prompt
from rich.table import Table
from rich.live import Live
from rich.align import Align


def extract_tool_call_from_template(model_response: str) -> dict:
    match = re.search(r"<tool_call>(.*?)<\|end_of_text\|>", model_response, re.DOTALL)
    if match:
        tool_call_str = match.group(1).strip()
        try:
            return json.loads(tool_call_str)
        except json.JSONDecodeError:
            print("Failed to parse tool call as JSON.")
    else:
        print("No tool call found in the output.")
        return {}


def get_spinner(text: str) -> Live:
    spinner = Spinner("dots", text=text)
    return Live(spinner, refresh_per_second=10)


def print_panel_and_wait(console: Console, header: str, body: Any):
    footer = Align.right(Text("Press Enter to continue", style="yellow bold"))
    body = str(body) if isinstance(body, dict) else body
    body = Text(body) if isinstance(body, str) else body
    group = Group(body, footer)
    console.print(Panel(group, title=Text(header, style="bold"), border_style="cyan"))
    input()


def highlight_granite_template_tags(input_text):
    text = Text(input_text)
    for match in re.finditer(r"<\|(.+?)\|>", input_text):
        start, end = match.span()
        text.stylize("bold blue", start, end)

    return text


def user_message(text: str, console: Console, wait_before: int = 0, wait: int = 2):
    sleep(wait_before)
    console.print(f"\n[bold red]❯[/] [bold cyan]{text}[/]\n")
    sleep(wait)


def prompt(text, default, wait_before=2):
    sleep(wait_before)
    user_question = Prompt.ask(
        f"\n[bold red]❯[/] [bold]{text}"
        " (press [r]Enter[/] for the exercise default)[/]\n[bold red]❯[/] ",
        default=default,
    )
    return user_question


def print_table(columns, rows, console, title=""):
    table = Table(title=title, show_lines=True)
    for c in columns:
        table.add_column(c, style="white")
    for r in rows:
        table.add_row(*r)
    console.print(table)


def request_prompt_form_user(user_message: str, default: str, console: Console):
    user_question = prompt(
        f"\n[bold red]❯[/] [bold]{user_message}",
        default=default,
    )
    # Define the user prompt
    user_prompt = [{"role": "user", "content": user_question}]
    print_panel_and_wait(
        header="Generated user prompt", body=str(user_prompt), console=console
    )
    return user_prompt
