import News
import os
from selection import parse_symbols

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
def get_content():
    import google.generativeai as genai
    if not GOOGLE_API_KEY or not os.getenv('GEMINI_MODEL'):
        raise ValueError('Set GOOGLE_API_KEY and GEMINI_MODEL before explicitly running the legacy adapter')
    genai.configure(api_key=GOOGLE_API_KEY)
    model = genai.GenerativeModel(os.environ['GEMINI_MODEL'])
    response = model.generate_content("You are a stock trading bot that analyses the news and based on the current events from the news you predict stock If you were to read the news and read the following, what stocks would you pick for the day. Only return the stock symbols and give me the top 10 you would pick. Return the stock symbols in a list with no numbers or extra characters EX: SPY, APL, NVDA. The news is as follows: " + str(News.getArticles()))
    content_text = response.text
    return content_text

def parse_text(text):
    return parse_symbols(text)


def main():
    return(parse_text(get_content()))

