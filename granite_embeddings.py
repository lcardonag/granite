from sentence_transformers import SentenceTransformer, util
from rich.console import Console
import utils
import ui

FRAGMENTS_HEADER = "Content Fragments"

# TODO - Use this model: "ibm-granite/granite-embedding-30m-english"
model_path = "ibm-granite/granite-embedding-30m-english"


console = Console()

# Load the Sentence Transformer model
ui.user_message(f"Loading the {model_path} model...", console)
model = SentenceTransformer(model_path)

document_fragments = [
    "A piano is a keyboard instrument that produces sound when its keys are depressed, "
    "activating an action mechanism where hammers strike strings. "
    "Modern pianos have a row of 88 black and white keys, tuned to a "
    "chromatic scale in equal temperament. A musician who specializes in piano"
    " is called a pianist.",
    "For example, the borrower may have to pay interest at a fixed rate "
    "once a year and repay the principal amount on maturity. "
    "Fixed-income securities (more commonly known as bonds)"
    " can be contrasted with equity securities "
    "(often referred to as stocks and shares) that create "
    "no obligation to pay dividends or any other form of income. ",
]

ui.user_message("Given the following text fragments:", console)
ui.print_table(
    columns=[FRAGMENTS_HEADER],
    rows=[[f] for f in document_fragments],
    console=console,
)
input_query = ui.prompt(
    "Write a sentence to test for similarity with the text fragments",
    default="How can I learn to play the piano?",
    wait_before=2,
)

ui.user_message(
    "Granite now calculates the embeddings"
    " for the user input and the content fragments.",
    console=console,
    wait_before=2,
    wait=4,
)
# encode queries and passages
query_embeddings = model.encode([input_query])
passage_embeddings = model.encode(document_fragments)

text_column = [input_query] + document_fragments
embeddings = query_embeddings.tolist() + passage_embeddings.tolist()
embeddings_column = [
    utils.to_string(float_list=float_embeddings, show=4)
    for float_embeddings in embeddings
]

rows = []
for i, t in enumerate(text_column):
    rows.append([t, ", ".join(embeddings_column[i])])

ui.print_table(columns=["Text", "Embeddings"], rows=rows, console=console)

# Calculate cosine similarity
similarity_scores = util.cos_sim(query_embeddings, passage_embeddings)
similarity_scores = [f"{x:.4f}" for x in similarity_scores.tolist()[0]]

rows = []
for i, f in enumerate(document_fragments):
    rows.append([f, similarity_scores[i]])

ui.user_message(
    "With the embeddings that Granite provides"
    " you calculate the semantic similarity by using [u]cosine similarity[/]",
    wait=4,
    console=console,
    wait_before=2,
)

# Convert to a human-readable format
ui.print_table(
    columns=[FRAGMENTS_HEADER, "Similarity Score"], rows=rows, console=console
)

console.print("[bold yellow]👋 bye![/bold yellow]")
