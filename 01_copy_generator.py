import os
import json
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

# Load environment variables
load_dotenv()

# Define the structured output model with top-level variation keys
class CopyVariation(BaseModel):
    headline: str = Field(description="The catchy headline for the ad")
    tagline: str = Field(description="A short, memorable tagline")
    body: str = Field(description="The main body text of the advertisement")
    cta: str = Field(description="Call to action (e.g., 'Shop Now', 'Learn More')")

class CopyResponse(BaseModel):
    variation_1: CopyVariation = Field(description="First ad copy variation")
    variation_2: CopyVariation = Field(description="Second ad copy variation")
    variation_3: CopyVariation = Field(description="Third ad copy variation")

def generate_copy(product_brief: str):
    """
    Calls OpenAI API to generate 3 ad copy variations with specific JSON keys.
    """
    # Initialize the LLM with temperature tuning for creativity
    # Temperature 0.8 is chosen to allow for creative and diverse copywriting variations.
    # Too low (e.g., 0.2) would make the output too repetitive and safe.
    # Too high (e.g., 1.2) might lead to hallucinations or incoherent JSON structure.
    llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0.8,
        max_retries=3
    )

    # Set up the output parser to ensure valid parseable JSON with requested structure
    parser = JsonOutputParser(pydantic_object=CopyResponse)

    system_prompt = (
        "You are an expert advertising copywriter. "
        "Your task is to generate 3 distinct ad copy variations based on the product brief provided. "
        "The output MUST be a JSON object with exactly three keys: 'variation_1', 'variation_2', and 'variation_3'. "
        "Each variation must include a headline, tagline, body text, and a call to action (CTA)."
    )
    
    user_prompt = "Product Brief: {brief}\n\n{format_instructions}"

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("user", user_prompt)
    ]).partial(format_instructions=parser.get_format_instructions())

    chain = prompt | llm | parser

    try:
        response = chain.invoke({"brief": product_brief})
        return response
    except Exception as e:
        return {"error": f"Failed to generate copy: {str(e)}"}

if __name__ == "__main__":
    example_brief = "New luxury perfume for men, brand name: Noir, target: 30-45 year old professionals"
    
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not found.")
    else:
        print(f"--- Generating Ad Copy Variations (Corrected JSON Format) ---")
        result = generate_copy(example_brief)
        print(json.dumps(result, indent=2))
