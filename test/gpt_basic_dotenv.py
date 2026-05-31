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
        temperature=0.1,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "2022년 월드컵 우승팀은 어디야?"},
        ],
    )

    print(response)
    print('----')
    print(response.choices[0].message.content)
 