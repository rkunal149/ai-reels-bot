from openai import OpenAI
client = OpenAI(api_key="YOUR_API_KEY")

def generate_script(topic):
    prompt = f"Create a 20 sec Instagram reel script on {topic}"
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content
