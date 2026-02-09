
import argparse
import random

def generate_text(text_type="random", length=100):
    if text_type == "marketing":
        templates = [
            "Открий бъдещето с нас!",
            "Революционизирайте бизнеса си днес!",
            "Иновативни решения за вашия успех."
        ]
        return random.choice(templates)
    else:
        # Simple random text generation
        words = ["lorem", "ipsum", "dolor", "sit", "amet", "consectetur", "adipiscing", "elit"]
        return " ".join(random.choices(words, k=length // 5))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate various types of text.")
    parser.add_argument("--type", type=str, default="random", help="Type of text to generate (e.g., 'random', 'marketing').")
    parser.add_argument("--length", type=int, default=100, help="Length of the generated text.")
    args = parser.parse_args()
    
    generated_text = generate_text(args.type, args.length)
    print(generated_text)
