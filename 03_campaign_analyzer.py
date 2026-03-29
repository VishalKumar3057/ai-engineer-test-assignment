import os
import io
from typing import List
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from pypdf import PdfReader
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Campaign Brief Analyzer API",
    description="API to analyze marketing campaign briefs using AI."
)

# --- Request Models ---
class BriefRequest(BaseModel):
    brief_text: str = Field(description="The full text of the campaign brief to analyze")

# --- Response Models ---
class AnalysisResponse(BaseModel):
    audience: str = Field(description="The target audience for the campaign")
    key_messages: List[str] = Field(description="List of 3-5 key messages to convey")
    tone: str = Field(description="The desired tone and voice of the campaign")
    channels: List[str] = Field(description="Recommended marketing channels (e.g., TikTok, LinkedIn, OOH)")
    risks: List[str] = Field(description="Potential execution risks or brand safety concerns")

# Initialize LangChain components
parser = JsonOutputParser(pydantic_object=AnalysisResponse)
llm = ChatOpenAI(model="gpt-4o", temperature=0)

# Define the analysis prompt
analysis_prompt = ChatPromptTemplate.from_template(
    "You are a Senior Strategic Planner at an ad agency. "
    "Analyze the following campaign brief and extract strategic insights.\n\n"
    "Brief Content:\n{brief}\n\n"
    "{format_instructions}"
).partial(format_instructions=parser.get_format_instructions())

# Create the analysis chain
analysis_chain = analysis_prompt | llm | parser

@app.post("/analyze-brief", response_model=AnalysisResponse)
async def analyze_brief_endpoint(request: BriefRequest):
    """
    Analyzes a campaign brief provided as structured JSON.
    """
    try:
        result = await analysis_chain.ainvoke({"brief": request.brief_text})
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.post("/analyze-pdf")
async def analyze_pdf_endpoint(file: UploadFile = File(...)):
    """
    Bonus: Analyzes a campaign brief uploaded as a PDF file.
    """
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a PDF.")
    
    try:
        content = await file.read()
        pdf_reader = PdfReader(io.BytesIO(content))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        
        if not text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from the PDF.")

        result = await analysis_chain.ainvoke({"brief": text})
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF Analysis failed: {str(e)}")

@app.get("/stream-analysis")
async def stream_analysis_endpoint(brief_text: str):
    """
    Bonus: Streams the analysis using SSE (Server-Sent Events).
    """
    async def event_generator():
        stream_prompt = ChatPromptTemplate.from_template(
            "Act as a Strategic Planner. Provide a step-by-step analysis of this campaign brief:\n\n{brief}\n\n"
            "Analyze: 1. Audience, 2. Key Messages, 3. Tone, 4. Channels, 5. Risks."
        )
        stream_chain = stream_prompt | llm
        
        try:
            async for chunk in stream_chain.astream({"brief": brief_text}):
                if chunk.content:
                    yield f"data: {chunk.content}\n\n"
            yield "data: [DONE]\n\n"
        except Exception as e:
            yield f"data: Error during streaming: {str(e)}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
