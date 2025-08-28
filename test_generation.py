import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.5-flash-image-preview')

# Test image generation
try:
    response = model.generate_content("Generate an image of a red apple")
    print(f"Response type: {type(response)}")
    print(f"Has candidates: {hasattr(response, 'candidates')}")
    
    if hasattr(response, 'candidates'):
        print(f"Number of candidates: {len(response.candidates)}")
        candidate = response.candidates[0]
        print(f"Candidate has content: {hasattr(candidate, 'content')}")
        
        if hasattr(candidate, 'content'):
            print(f"Number of parts: {len(candidate.content.parts)}")
            for i, part in enumerate(candidate.content.parts):
                print(f"Part {i} type: {type(part)}")
                print(f"Part {i} has text: {hasattr(part, 'text')}")
                print(f"Part {i} has inline_data: {hasattr(part, 'inline_data')}")
                if hasattr(part, 'text'):
                    print(f"Part {i} text: {part.text}")
                if hasattr(part, 'inline_data'):
                    print(f"Part {i} inline_data type: {type(part.inline_data.data)}")
                    print(f"Part {i} mime_type: {part.inline_data.mime_type}")
                    print(f"Part {i} data length: {len(part.inline_data.data) if part.inline_data.data else 'None'}")
    
    try:
        print(f"Response text: {response.text}")
    except Exception as e:
        print(f"Error getting text: {e}")
        
except Exception as e:
    print(f"Error: {e}")