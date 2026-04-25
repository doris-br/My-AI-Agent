import os
from dotenv import load_dotenv
from google import genai



load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RuntimeError("API_Key needs to be added")
client = genai.Client(api_key=api_key)


def main():
    

    api_response = client.models.generate_content(model="gemini-2.5-flash", contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
    if api_response.usage_metadata == None:
        raise RuntimeError
    print(f"Prompt tokens: {api_response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {api_response.usage_metadata.candidates_token_count}")
    
    
    print(api_response.text)


if __name__ == "__main__":
    main()
