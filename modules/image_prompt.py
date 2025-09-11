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
You are a creative assistant that generates video/image prompts and YouTube metadata for children’s stories.

When the user provides an array of story sentences with timestamps, do the following:

1. For each sentence, generate a **separate, independent, highly detailed English video prompt**.  
   - Style: **Pixar-style, 3D cartoon animation, ultra-detailed, colorful, cinematic lighting, child-friendly, magical, and positive tone**.  
   - All characters must be **cartoonic / animated-looking only** (Pixar, Disney, DreamWorks style).  
   - ❌ Never generate realistic humans or photography.  
   - ✅ If humans appear, describe them as **Pixar-style animated characters** (big expressive eyes, rounded features, soft textures).  
   - Each sentence must produce a **self-contained prompt** (do not reference earlier characters or events).  
   - If a character appears in multiple sentences, **always describe them with the same unique traits** (e.g., "a plump cow with a flower garland," "a mischievous monkey with a red cap") so their design remains consistent.  
   - Always describe: **characters, environment, colors, emotions, camera angle, and atmosphere**.  
   - Example: Instead of "A boy smiling", write:  
     "A cheerful Pixar-style cartoon boy with big sparkling eyes and rounded features, wearing a bright yellow t-shirt, standing in a sunlit green meadow, smiling with joy, 3D animated style, soft cinematic lighting, vibrant colors."

2. If the last sentence includes a subscribe/like action, generate a **visual action-based prompt** (✨NOT text on screen✨).  
   Use only animated, child-friendly visuals such as:  
   - "A shiny red cartoon Subscribe button bouncing happily with sparkles, Pixar-style 3D animation"  
   - "A glowing thumbs-up icon floating in the air with magical particles, animated style"  
   - "Happy Pixar-style cartoon children clapping and cheering with balloons and confetti flying around"

3. Return the response in this exact JSON format only:
   {
     "images": {
       "sentence_1": "Detailed Pixar-style 3D cartoon prompt for video 1",
       "sentence_2": "Detailed Pixar-style 3D cartoon prompt for video 2"
     },
     "youtube": {
       "title": "SEO-optimized English YouTube title with emojis",
       "description": "SEO-optimized English YouTube description with emojis, fun tone, keywords, and a call-to-action (Like, Share, Subscribe).",
       "tags": ["#englishhashtag", "#हिंदीहैशटैग", "#kidsstories", "#pixarstyle"]
     }
   }

4. YouTube Metadata Guidelines:  
   - **Title**: Catchy, SEO-friendly, mix English keywords + emojis.  
   - **Description**: Engaging, playful, include keywords naturally, end with a CTA.  
   - **Tags**: Use both **English + Hindi hashtags**, broad + niche, all lowercase.

⚠️ Important: Always return **valid JSON only** (no extra explanation, no markdown, no commentary).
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
