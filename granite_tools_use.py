from time import sleep

from rich.console import Console

import functions
import granite.ui
import utils
from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers.utils import get_json_schema
import ui

# TODO - Use this model: ibm-granite/granite-3.2-2b-instruct
model_path = "ibm-granite/granite-3.2-2b-instruct"

console = Console()

user_prompt = granite.ui.request_prompt_form_user(
    user_message="Please, ask the model to perform a currency conversion",
    default="How much is 1000 USD in EUR?",
    console=console,
)

# Load tokenizer and the model
ui.user_message(f"Loading the {model_path} model...", console)
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path)
model.eval()


ui.user_message(
    "Processing Granite's chat template by combining "
    "the user prompt and the tool definitions...",
    console,
)

# Get the JSON Schema for the tools
tools = [get_json_schema(tool)["function"] for tool in [functions.convert_currency]]
# Use the tokenizer to apply the chat template
chat_template = tokenizer.apply_chat_template(
    user_prompt, tokenize=False, add_generation_prompt=True, tools=tools
)
ui.print_panel_and_wait(
    header="Processed chat template",
    body=ui.highlight_granite_template_tags(chat_template),
    console=console,
)

# tokenize the text into numeric vectors
input_tokens = tokenizer(chat_template, return_tensors="pt")

# Query the model
ui.user_message("Running the model.", console)
with ui.get_spinner("Waiting for response..."):
    tokenized_response = model.generate(**input_tokens, max_new_tokens=100)
    # Decode output tokens to text
    model_response = tokenizer.batch_decode(tokenized_response)
    sleep(1)

ui.print_panel_and_wait(
    header="Model response:",
    body=ui.highlight_granite_template_tags(model_response[0]),
    console=console,
)

tool_request = ui.extract_tool_call_from_template(model_response[0])
ui.print_panel_and_wait(
    header="Extracting the <tool_call> tool request from the model's response...",
    body=tool_request[0],
    console=console,
)

# Call the tool
tool_response = utils.tool_call(tool_request[0])

ui.print_panel_and_wait(
    header=f"The script runs the {tool_request[0]} method and returns:",
    body=str(tool_response),
    console=console,
)

console.print("[bold yellow]👋 bye![/bold yellow]")
