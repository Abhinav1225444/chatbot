import openai

client = openai.OpenAI(api_key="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")  

def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            break
        response = chat_with_gpt(user_input)
        print("Chatbot:", response)
