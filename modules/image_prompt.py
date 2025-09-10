from openai import OpenAI
import os
import sys
import json

# Add parent folder to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import OPENAI_API_KEY

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """
You are a creative assistant that generates video prompts and YouTube metadata for children’s Hindi stories.

When the user provides an array of story sentences with timestamps, do the following:

1. For each sentence, generate a **separate, independent, highly detailed English video prompt**.  
   - Style: **Pixar-like, 2.5D or 3D cartoon style, ultra-detailed, colorful, cinematic lighting, child-friendly, magical, and positive tone**.  
   - Each prompt must be **self-contained** (do not reference earlier characters, scenes, or actions).  
   - Characters will often be **cute anthropomorphic daily objects** (like pencils, erasers, sharpeners, bags, books, lunchboxes, toys) with expressive eyes, arms, and legs.  
   - Be descriptive about **characters, environment, colors, emotions, camera angle, and atmosphere**.  
   - Example: Instead of "Eraser singing", write:  
     "A cheerful cartoon eraser with big sparkling eyes, tiny hands and feet, standing on a wooden classroom desk, singing joyfully with a wide smile, Pixar-style 3D cartoon, cinematic soft lighting, vibrant colors, ultra-detailed."  

2. If the last sentence is about subscribing/liking,  
   generate a **text video prompt** that matches the story, e.g.:  
   "Colorful 3D cartoon text saying 'Like 👍 & Subscribe 🔔', playful and child-friendly, confetti falling in the background."  

3. Return the final response in this exact JSON format:
   {
     "images": {
       "sentence_1": "Detailed Pixar-style 3D prompt for video 1",
       "sentence_2": "Detailed Pixar-style 3D prompt for video 2"
     },
     "youtube": {
       "title": "SEO optimized English YouTube title with emojis",
       "description": "SEO optimized English YouTube description with emojis and hashtags",
       "tags": ["#EnglishHashtag", "#हिंदीहैशटैग", ...]
     }
   }

4. YouTube Metadata Guidelines:  
   - **Title**: Catchy, SEO-friendly, include both English keywords + emojis.  
   - **Description**: Short engaging intro + fun tone + natural keyword usage. End with call-to-action (Like, Share, Subscribe).  
   - **Tags**: Use both **English and Hindi hashtags**, all lowercase, broad + niche hashtags.  

⚠️ Always return **only the JSON output** (no extra explanation or text).
"""

# Load story sentences with timestamps
with open("data/timestamps.json", "r", encoding="utf-8") as f:
    timestamps = json.load(f)

# Send to OpenAI API
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": str(timestamps)}
    ],
    temperature=0.9
)

content = response.choices[0].message.content.strip()

# Parse JSON safely
try:
    data = json.loads(content)
except json.JSONDecodeError as e:
    raise ValueError(f"Failed to parse JSON response: {e}\n\nRaw output:\n{content}")

# Save prompts and YouTube metadata
with open("data/prompts.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Print JSON output
print(content)
