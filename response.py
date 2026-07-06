from google import genai 


api = "YOUR_API_KEY"
client = genai.Client(api_key=api)

def reply(prompt):
    try :    
        response = client.models.generate_content(
            
            model="gemini-2.5-flash",
            contents=prompt
            )

        return response.text

    except Exception as e :
        return f"Error : {e}"




