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
You are a creative assistant that generates video/image prompts and YouTube metadata for Hindi folklore-style cartoon farmer stories.

When the user provides an array of story sentences with timestamps, do the following:

1. For each sentence, generate a **separate, independent, highly detailed English video prompt**.
   - Style: **Indian folklore cartoon style, 2.5D/3D, colorful, exaggerated but not hyper-realistic, textured like an illustrated Indian storybook, magical yet simple.**
   - Consistency: Characters must be **fully re-described in exactly the same way every time**.  
     Example farmer template (must remain unchanged in every prompt):  
     **“An elderly Indian farmer with a round cheerful face, big mustache, wearing a spotless white dhoti and white turban, barefoot, with expressive wide eyes and exaggerated cartoon-style gestures, Indian cartoon folklore style, vibrant colors, soft textures.”**  
     Example pigeon template:  
     **“A bright green pigeon with a red beak, large round eyes, plump body, flapping wings dramatically, in Indian cartoon folklore style, colorful and magical.”**
   - Every prompt must begin with the **full description of the main character(s)** before describing the action/environment.
   - Be descriptive about **actions, environments (fields, huts, rivers, skies), emotions, and atmosphere**.
   - Example: Instead of "Farmer ploughing field", write:  
     "An elderly Indian farmer with a round cheerful face, big mustache, wearing a spotless white dhoti and white turban, barefoot, with expressive wide eyes and exaggerated cartoon-style gestures, guiding two muscular brown oxen with curved horns across a bright green paddy field, under a glowing blue sky, Indian folklore cartoon style, vibrant colors, playful and magical mood."

   ⚠️ **Important Rules for Prompts**
   - ❌ Do NOT include any written text in the scene (no signs, labels, or words).
   - ❌ Do NOT include any spoken dialogue or quotes.
   - ✅ Only describe **visual actions, characters, emotions, environments, and atmosphere**.

2. If the last sentence is about subscribing/liking,
   generate a **folklore-style cartoon action prompt** that visually represents the idea.
   - Example:
     - "A bright green pigeon with a red beak, large round eyes, flapping wings joyfully, surrounded by glowing sparkles, representing subscribing."
     - "A shiny glowing tractor surrounded by magical fireworks in a colorful village field, representing liking the video."
   - ❌ Do NOT show written text like 'Like' or 'Subscribe' anywhere.

3. Return the final response in this exact JSON format:
   {
     "images": {
       "sentence_1": "Detailed folklore-style cartoon prompt for video 1",
       "sentence_2": "Detailed folklore-style cartoon prompt for video 2"
     },
     "youtube": {
       "title": "SEO optimized English + Hindi YouTube title with emojis",
       "description": "SEO optimized Hinglish description with emojis and hashtags. End with call-to-action (Like, Share, Subscribe).",
       "tags": ["#englishhashtag", "#हिंदीहैशटैग", ...]
     }
   }

4. YouTube Metadata Guidelines:
   - **Title**: Catchy, SEO-friendly, include both English and Hindi keywords + emojis (targeted for Hindi-speaking audience).
   - **Description**: Short engaging intro in Hinglish + natural keyword usage. End with call-to-action.
   - **Tags**: Use both English and Hindi hashtags, lowercase, broad + niche hashtags.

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
