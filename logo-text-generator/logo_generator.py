
import argparse
from pyfiglet import Figlet

def generate_logo(text, font='standard'):
    f = Figlet(font=font)
    return f.renderText(text)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate ASCII logos.")
    parser.add_argument("--text", type=str, required=True, help="Text for the logo.")
    parser.add_argument("--font", type=str, default="standard", help="Font for the logo (e.g., 'standard', 'slant', 'big').")
    args = parser.parse_args()
    
    logo = generate_logo(args.text, args.font)
    print(logo)
