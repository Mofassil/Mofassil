import json, random, re
import os

try:
    # Load data
    with open("data/quotes.json", "r", encoding="utf-8") as f:
        quotes = json.load(f)
    with open("data/funfacts.json", "r", encoding="utf-8") as f:
        funfacts = json.load(f)
    
    # Pick random ones
    quote = random.choice(quotes)
    funfact = random.choice(funfacts)
    
    # Read README
    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()
    
    # Replace placeholders
    readme = re.sub(r"{{QUOTE}}", quote, readme)
    readme = re.sub(r"{{FUN_FACT}}", funfact, readme)
    
    # Save README
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)
    
    print("✅ README updated successfully!")
    
except Exception as e:
    print(f"❌ Error updating README: {e}")