from transformers import AutoModelForCasualLM, AutoTokenizer, pipeline

MODEL_NAME = "gpt2"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCasualLM.from_pretrained(MODEL_NAME)

generator = pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer
)

def run_inference(prompt: str):
    return generator(prompt, max_length=150)[0]["generated_text"]
    