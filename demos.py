from groq import Groq
client = Groq(api_key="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")
completeion=client.chat.completions.create()
model=openai/gpt-4
messages=[
    {"role": "system", "content": "implement yourstyle.",
    },
    {"role": "user", "content": "ur fav style."
     }
     actions=["the birds flew high in the sky."]
     ],
temperature=0.7
max_tokens=150  
