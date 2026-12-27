from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def ask_ai(question):

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=question
    )

    return response.output_text
from openai import OpenAI

from config import OPENAI_API_KEY


client = OpenAI(api_key=OPENAI_API_KEY)


def ask_ai(question):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=question,
    )

    return response.output_text
