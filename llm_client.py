"""
ProjectLens AI - LLM Client

Communicates with OpenAI and returns the generated
response together with execution metrics.
"""

import time

from openai import (
    OpenAI,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APITimeoutError,
    APIError
)

from config import Config


def call_llm(system_prompt, user_prompt, json_output=False):
    """Send prompts to OpenAI and return the response."""

    # Validate that the API configuration is available.
    Config.validate()

    # Create the OpenAI client using our private API key.
    client = OpenAI(
        api_key=Config.OPENAI_API_KEY,
        timeout=Config.REQUEST_TIMEOUT,
        max_retries=1
    )

    # Separate system instructions from user content.
    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    # Store API parameters in a dictionary.
    request_parameters = {
        "model": Config.OPENAI_MODEL,
        "messages": messages,
        "temperature": 0.2,
        "max_completion_tokens": 5000
    }

    # Refined prompts can request a JSON response.
    if json_output:
        request_parameters["response_format"] = {
            "type": "json_object"
        }

    # Record the starting time.
    start_time = time.perf_counter()

    try:

        # Send the request to the OpenAI API.
        response = client.chat.completions.create(
            **request_parameters
        )

    except AuthenticationError:
        raise RuntimeError(
            "OpenAI authentication failed. Check your API key."
        ) from None

    except RateLimitError:
        raise RuntimeError(
            "OpenAI rate limit or usage quota exceeded."
        ) from None

    except APITimeoutError:
        raise RuntimeError(
            "The OpenAI request timed out."
        ) from None

    except APIConnectionError:
        raise RuntimeError(
            "Unable to connect to OpenAI."
        ) from None

    except APIError as error:
        raise RuntimeError(
            f"OpenAI API request failed: {type(error).__name__}"
        ) from None

    # Calculate the elapsed execution time.
    elapsed_time = time.perf_counter() - start_time

    # Extract the first generated response.
    choice = response.choices[0]

    # Reject incomplete or interrupted responses.
    if choice.finish_reason != "stop":
        raise RuntimeError(
            f"Incomplete LLM response: {choice.finish_reason}"
        )

    content = choice.message.content

    # Check that the model returned usable content.
    if not content or not content.strip():
        raise RuntimeError(
            "The LLM returned an empty response."
        )

    # Extract actual API token consumption.
    usage = response.usage

    # Return the response and execution metrics.
    return {
        "content": content,
        "model": response.model,
        "input_tokens": (
            usage.prompt_tokens if usage else None
        ),
        "output_tokens": (
            usage.completion_tokens if usage else None
        ),
        "total_tokens": (
            usage.total_tokens if usage else None
        ),
        "response_time_seconds": round(elapsed_time, 2),
        "finish_reason": choice.finish_reason
    }


# Independent API connectivity test.
if __name__ == "__main__":

    try:

        print("=== PROJECTLENS AI: API CONNECTION TEST ===")

        result = call_llm(
            system_prompt=(
                "You are a project management assistant."
            ),
            user_prompt=(
                "In one sentence, explain the purpose of "
                "Earned Value Management."
            )
        )

        print("\n=== MODEL RESPONSE ===")
        print(result["content"])

        print("\n=== EXECUTION METRICS ===")
        print(f"Model: {result['model']}")
        print(f"Input tokens: {result['input_tokens']}")
        print(f"Output tokens: {result['output_tokens']}")
        print(f"Total tokens: {result['total_tokens']}")
        print(
            f"Response time: "
            f"{result['response_time_seconds']} seconds"
        )
        print(f"Finish reason: {result['finish_reason']}")

        print("\nAPI connection successful.")

    except (ValueError, RuntimeError) as error:

        print(f"Application error: {error}")
        raise SystemExit(1)
