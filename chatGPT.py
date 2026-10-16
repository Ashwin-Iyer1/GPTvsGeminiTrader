import News
import os
from selection import parse_symbols

GPTApikey = os.getenv("GPTAPIKEY")

def get_response():
  from openai import OpenAI
  if not GPTApikey or not os.getenv('OPENAI_MODEL'):
    raise ValueError('Set GPTAPIKEY and OPENAI_MODEL before explicitly running the legacy adapter')
  client = OpenAI(api_key=GPTApikey, timeout=30, max_retries=0)
  global completion_content
  response = client.chat.completions.create(
    model=os.environ['OPENAI_MODEL'],
    messages=[
      {
        "role": "system",
        "content": "You are a stock trading bot that analyses the news and based on the current events from the news you predict stock. Give me the stock symbol, not name"
      },
      {
        "role": "user",
        "content": "If you were to read the news and read the following, what stocks would you pick for the day. Only return the stock symbols and give me the top 10 you would pick. Return the stock symbols in a list with no numbers or extra characters. Only return stocks traded in U.S markets, do not return any crypto currency.  EX: SPY, APL, NVDA"
      },
      {
        "role": "user",
        "content": str(News.getArticles())
      }
    ],
    temperature=1,
    max_tokens=256,
    top_p=1,
    frequency_penalty=0,
    presence_penalty=0
  )

  completion_content = response.choices[0].message.content
  return completion_content

def strip_text(text):
  return parse_symbols(text)


def main():
  get_response()
  return strip_text(completion_content)

