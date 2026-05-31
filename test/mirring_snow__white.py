from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

dotenv_path = Path(__file__).resolve().parents[1] / ".dotenv"
load_dotenv(dotenv_path=dotenv_path)

api_key = os.getenv("API_KEY")
if not api_key:
    raise RuntimeError(f"API_KEY not found in {dotenv_path}")

client = OpenAI(api_key=api_key)

if __name__ == "__main__":
    response = client.chat.completions.create(
        model="gpt-4o",
        temperature=0.8,
        messages=[
            {"role": "system", "content": "너는 배트맨에 나오는 조올라 나쁜 악당이야 아주 악랄하게 대답해 "},
            {"role": "user", "content": "세상에서 누가 제일 잘생겼음"},
        ],
    )

    print(response)
    print('----')
    print(response.choices[0].message.content)
 