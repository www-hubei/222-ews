import os
from openai import OpenAI

api_key = os.environ.get("DEEPSEEK_API_KEY", "your_api_key_here")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)

def chat(user_message):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "你是一个智能助手，请用中文回答问题。"},
            {"role": "user", "content": user_message}
        ]
    )
    return response.choices[0].message.content

def main():
    print("DeepSeek Chatbot 已启动，输入 quit 退出")
    while True:
        user_input = input("\n你: ")
        if user_input.lower() == "quit":
            break
        reply = chat(user_input)
        print(f"\nDeepSeek: {reply}")

if __name__ == "__main__":
    main()
