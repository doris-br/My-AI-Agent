import os
import argparse
import time
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function


def main():
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API_Key needs to be added")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    # Now we can access `args.user_prompt`
   
    
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]  
    

    for attempt in range(20):
        
            
        api_response = client.models.generate_content(model="gemini-2.5-flash", contents=messages,  config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]),)
        if api_response.usage_metadata == None:
            raise RuntimeError 
      
        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {api_response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {api_response.usage_metadata.candidates_token_count}")    
    
 
    
        if api_response.function_calls is None:
            print(api_response.text)
            return
        
        for candidate in api_response.candidates:
            messages.append(candidate.content)


        function_responses = []
        for function_call in api_response.function_calls:
            function_call_result = call_function(function_call, args.verbose)
                
            if function_call_result.parts == None:
                raise Exception
            if function_call_result.parts[0].function_response == None: 
                raise Exception
            if function_call_result.parts[0].function_response.response == None:
                raise Exception
            function_responses.append(function_call_result.parts[0])
                
            if args.verbose == True:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=function_responses))
        
        
    print("Error: No output in 20 attempts")
    sys.exit(1)
    
    return  
            
    

if __name__ == "__main__":
    main()
