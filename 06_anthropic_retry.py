import os
from anthropic import Anthropic, RateLimitError
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type
)
from dotenv import load_dotenv

load_dotenv()

# Task Q1: Anthropic API with 3-retry rate limit logic
# Client instantiation is outside the function to avoid recreation on every retry.
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY", "dummy_key"))

@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    retry=retry_if_exception_type(RateLimitError),
    before_sleep=lambda retry_state: print(f"Rate limit hit. Retrying... (Attempt {retry_state.attempt_number})")
)
def call_anthropic_api(prompt: str):
    """
    Calls the Anthropic API with 3-retry logic for rate limits.
    """
    try:
        response = client.messages.create(
            model="claude-3-opus-20240229",
            max_tokens=1024,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text
    except RateLimitError as e:
        # Re-raising to trigger tenacity retry
        raise e
    except Exception as e:
        return f"Unexpected Error: {str(e)}"

if __name__ == "__main__":
    print("Anthropic Retry Logic (Task Q1) initialized.")
    # result = call_anthropic_api("Test prompt")
