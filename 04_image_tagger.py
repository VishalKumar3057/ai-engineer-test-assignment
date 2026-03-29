import os
import json
import base64
import mimetypes
from typing import List
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain_core.output_parsers import JsonOutputParser

# Load environment variables
load_dotenv()

# Define the structured output model
class ImageTags(BaseModel):
    filename: str = Field(description="The name of the image file")
    alt_text: str = Field(description="A detailed, descriptive alt text for accessibility and SEO")
    tags: List[str] = Field(description="List of 5-10 descriptive tags for image categorization")
    brand_safety_score: int = Field(description="A score from 1-10 evaluating brand suitability (10 = safe, 1 = hazardous)")
    use_cases: List[str] = Field(description="Recommended marketing use cases")

# Initialize LangChain Vision model
parser = JsonOutputParser(pydantic_object=ImageTags)
llm = ChatOpenAI(model="gpt-4o", temperature=0)

def encode_image(image_path):
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def tag_single_image(image_path):
    """
    Sends an image to GPT-4o with dynamic MIME type handling.
    """
    try:
        base64_image = encode_image(image_path)
        filename = os.path.basename(image_path)
        
        # Dynamically determine MIME type
        mime_type, _ = mimetypes.guess_type(image_path)
        if not mime_type:
            mime_type = "image/jpeg" # Fallback
        
        message = HumanMessage(
            content=[
                {
                    "type": "text", 
                    "text": f"Analyze this marketing image. Filename: '{filename}'.\n\n{parser.get_format_instructions()}"
                },
                {
                    "type": "image_url", 
                    "image_url": {"url": f"data:{mime_type};base64,{base64_image}"}
                }
            ]
        )
        
        response = llm.invoke([message])
        return parser.parse(response.content)
    except Exception as e:
        return {"filename": os.path.basename(image_path), "error": str(e)}

def batch_process_images(folder_path, output_file="tags_output.json"):
    supported_extensions = (".jpg", ".jpeg", ".png", ".webp")
    results = []
    
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' not found.")
        return

    files = [f for f in os.listdir(folder_path) if f.lower().endswith(supported_extensions)]
    print(f"Starting batch processing for {len(files)} images...")
    
    for filename in files:
        print(f"Processing: {filename}...")
        image_path = os.path.join(folder_path, filename)
        tag_data = tag_single_image(image_path)
        results.append(tag_data)
        
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Batch processing complete. Results saved to {output_file}")

if __name__ == "__main__":
    batch_process_images("images")
