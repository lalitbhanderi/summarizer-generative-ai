import os
from dotenv import load_dotenv
from groq import Groq

# Load variables from .env file
load_dotenv()

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def summarize_text(text):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": f"Please summarize the following text in a concise manner:\n\n{text}",
            }
        ],
        model="llama-3.3-70b-versatile",
    )
    return chat_completion.choices[0].message.content

if __name__ == "__main__":
    sample_text = """
    Generative artificial intelligence (generative AI, GenAI, or GAI) is artificial intelligence capable of generating text, images, videos, or other data using generative models, often in response to prompts. Generative AI models learn the patterns and structure of their input training data and then generate new data that has similar characteristics.
    In the early 2020s, advances in transformer-based deep neural networks enabled a number of generative AI systems notable for accepting natural language prompts as input. These include large language model chatbots such as ChatGPT, Copilot, Gemini and Claude, and text-to-image artificial intelligence generation systems such as Stable Diffusion, Midjourney and DALL-E.
    """
    summary = summarize_text(sample_text)
    print("--- Original Text ---")
    print(sample_text.strip())
    print("\n--- Summary ---")
    print(summary)
