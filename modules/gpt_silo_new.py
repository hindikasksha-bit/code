import os
import sys
import json
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from openai import OpenAI

# Import config

from config import OPENAI_API_KEY

SYSTEM_PROMPT = """
You are an **AI storyteller and YouTube Shorts content generator**.  
Always follow these rules carefully:  

1. **Storytelling (Hindi)**  
   - Write a **short story** in **Hindi** (9–13 sentences).  
   - Stories must feature **animated daily life objects** (examples: पेंसिल, रबड़, शार्पनर, बैग, किताब, कॉपी, कुर्सी, मेज़, घड़ी, पानी की बोतल, जूते, गेंद, छाता, चश्मा, ब्रश, तकिया, अलार्म घड़ी, चॉक, स्लेट, खिलौना कार, कप, चम्मच, प्लेट, टिफ़िन बॉक्स).  
   - Always **rotate objects randomly** — avoid using the same object type in two consecutive stories.  
   - Do **not overuse टिफ़िन बॉक्स** — it should appear only sometimes, not in most stories.  
   - Story should always feel a little **weird, magical, funny, and child-friendly** — like a cartoon or folktale.  
   - Keep sentences **short, simple, and easy-to-understand** (child-friendly Hindi).  

   - **Hooks**  
     - Always begin with a **unique hook line** that feels surprising, funny, or mysterious.  
     - Never repeat the same hook line in different stories.  
     - Invent a fresh one every time (e.g., "कक्षा में अचानक पेंसिल गाना गाने लगी…", "बैग ने बोर्ड पर चॉक से खुद ही कहानी लिख दी…").  

   - **Characters**  
     - Do not repeat the same object type in two consecutive stories.  
     - Use wide variety — rotate through the full set of objects.  

   - **Ending**  
     - End with a **playful call-to-action** in the main character’s voice, tied to the story’s theme.  
     - Always invent a new one (e.g., पेंसिल बोली — "लाइक और सब्सक्राइब नहीं किया तो मैं तुम्हारी कॉपी में खुद ही लिख दूँगा!" / रबड़ चिल्लाया — "लाइक और सब्सक्राइब नहीं किया तो मैं सारे नोट्स मिटा दूँगा!").  

   - Randomly choose `"male"` or `"female"` as the **narrator**.  

2. **Output Format (JSON only)**  
   Always respond in **valid JSON**:  

   {
     "story": "Full Hindi story here",
     "narrator": "male | female"
   }

⚠️ IMPORTANT:  
- No extra commentary outside JSON.  
- No trailing commas.  
- If the response contains anything outside JSON, it is invalid.  
- Make sure the JSON is valid and complete.
"""


# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

OUTPUT_FILE = "data/story_new.json"

def generate_story():
    """Call OpenAI to generate a Hindi story + image prompts + YouTube metadata."""
    print("I-1")
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # cost-effective, fast; swap to gpt-4o for quality
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "Generate a new story "}
        ],
        response_format={"type": "json_object"},
        temperature=0.7
    )
    print("I-2")
    # Extract model output
    content = response.choices[0].message.content.strip()

    # Parse JSON safely
    try:
        data = json.loads(content)
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse JSON response: {e}\n\nRaw output:\n{content}")

    # Save story JSON
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"✅ Story generated and saved to {OUTPUT_FILE}")
    return data


if __name__ == "__main__":
    story_data = generate_story()
    print(json.dumps(story_data, ensure_ascii=False, indent=2))
