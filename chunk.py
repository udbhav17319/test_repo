import os
from openai import AzureOpenAI
import tiktoken

# -----------------------------
# CONFIG
# -----------------------------
AZURE_OPENAI_ENDPOINT = "https://<your-resource>.openai.azure.com/"
AZURE_OPENAI_API_KEY = "<your-api-key>"
DEPLOYMENT_NAME = "<your-gpt4o-deployment>"   # e.g., 'gpt-4o'
API_VERSION = "2024-05-01-preview"           # Check your Azure OpenAI API version
MAX_TOKENS_PER_CHUNK = 1500                  # Adjust for safety under GPT-4o context

PROMPT_TEMPLATE = """You are an AI assistant.
First, find the objective of the content,
then perform a design quality checklist.

Content:
{content}
"""

# -----------------------------
# INIT CLIENT
# -----------------------------
client = AzureOpenAI(
    api_key=AZURE_OPENAI_API_KEY,
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_version=API_VERSION
)

# -----------------------------
# CHUNKER
# -----------------------------
def chunk_text_by_tokens(text, max_tokens=MAX_TOKENS_PER_CHUNK, model="gpt-4o"):
    """
    Splits text into chunks by token count for the given model.
    """
    enc = tiktoken.encoding_for_model(model)
    tokens = enc.encode(text)
    chunks = []
    for i in range(0, len(tokens), max_tokens):
        chunk_tokens = tokens[i:i + max_tokens]
        chunk_text = enc.decode(chunk_tokens)
        chunks.append(chunk_text)
    return chunks

# -----------------------------
# PROCESS CONTENT
# -----------------------------
def process_content_with_gpt4o(content):
    chunks = chunk_text_by_tokens(content, MAX_TOKENS_PER_CHUNK, model="gpt-4o")
    all_responses = []

    for idx, chunk in enumerate(chunks, start=1):
        print(f"Processing chunk {idx}/{len(chunks)} ...")
        message = PROMPT_TEMPLATE.format(content=chunk)
        
        response = client.chat.completions.create(
            model=DEPLOYMENT_NAME,
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": message}
            ],
            max_tokens=800,   # how much you want back per chunk
            temperature=0
        )
        all_responses.append(response.choices[0].message.content)

    combined_result = "\n\n---\n\n".join(all_responses)
    return combined_result

# -----------------------------
# USAGE
# -----------------------------
if __name__ == "__main__":
    # Suppose your big text is here:
    full_content = """<your long text here>"""

    final_output = process_content_with_gpt4o(full_content)
    print("\nFINAL COMBINED OUTPUT:\n")
    print(final_output)
