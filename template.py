"""
Day 1 — LLM API Foundation
AICB-P1: AI Practical Competency Program, Phase 1

Instructions:
    1. Fill in every section marked with TODO.
    2. Do NOT change function signatures.
    3. Copy this file to solution/solution.py when done.
    4. Run: pytest tests/ -v
"""

import os
import time
from typing import Any, Callable

# ---------------------------------------------------------------------------
# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
    prompt: str,
    model: str = OPENAI_MODEL,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API and return the response text + latency.

    Args:
        prompt:      The user message to send.
        model:       The OpenAI model to use (default: gpt-4o).
        temperature: Sampling temperature (0.0 – 2.0).
        top_p:       Nucleus sampling threshold.
        max_tokens:  Maximum number of tokens to generate.

    Returns:
        A tuple of (response_text: str, latency_seconds: float).

    Hint:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    """
    # TODO: import OpenAI, create client, call chat.completions.create,
    #       measure start/end time, return (response_text, latency)
    # raise NotImplementedError("Implement call_openai")

    # Khởi tạo client
   
    from openai import OpenAI
    import os
    model = "gpt-4o"
    client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))
    # Đo thời gian bắt đầu
    start_time = time.time()
    # Gọi API
    response = client.chat.completions.create(
        model= model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        top_p=0.9,
        max_tokens=256,
    )
    end_time = time.time()
    latency = max(end_time - start_time, 1e-6)

    # Lấy nội dung trả về
    response_text = response.choices[0].message.content

    return response_text, latency

     
# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API using gpt-4o-mini and return the
    response text + latency.

    Args:
        prompt:      The user message to send.
        temperature: Sampling temperature (0.0 – 2.0).
        top_p:       Nucleus sampling threshold.
        max_tokens:  Maximum number of tokens to generate.

    Returns:
        A tuple of (response_text: str, latency_seconds: float).

    Hint:
        Reuse call_openai() by passing model=OPENAI_MINI_MODEL.
    """
    # TODO: call call_openai with model=OPENAI_MINI_MODEL
    #raise NotImplementedError("Implement call_openai_mini")
    from openai import OpenAI
    import os 
    model = "gpt-4o-mini"
    client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))
    # Đo thời gian bắt đầu
    start_time = time.time()
    # Gọi API
    response = client.chat.completions.create(
        model= model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        top_p=0.9,
        max_tokens=256,
    )
    end_time = time.time()
    latency = max(end_time - start_time, 1e-6)

    text = response.choices[0].message.content

    return text, latency
# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:
    """
    Call both gpt-4o and gpt-4o-mini with the same prompt and return a
    comparison dictionary.

    Args:
        prompt: The user message to send to both models.

    Returns:
        A dict with keys:
            - "gpt4o_response":      str
            - "mini_response":       str
            - "gpt4o_latency":       float
            - "mini_latency":        float
            - "gpt4o_cost_estimate": float  (estimated USD for the response)

    Hint:
        Cost estimate = (len(response.split()) / 0.75) / 1000 * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
        (0.75 words ≈ 1 token is a rough approximation)
    """
    # TODO: call call_openai and call_openai_mini, assemble and return the dict
    #raise NotImplementedError("Implement compare_models")

    # Gọi gpt-4o
    gpt4o_response, gpt4o_latency = call_openai(
        prompt=prompt,
        model=OPENAI_MODEL
    )

    # Gọi gpt-4o-mini
    mini_response, mini_latency = call_openai_mini(
        prompt=prompt,
        model=OPENAI_MINI_MODEL
    )

    
    # Số token ~ words / 0.75
    estimated_tokens = len(gpt4o_response.split()) / 0.75

    gpt4o_cost_estimate = (
        estimated_tokens / 1000
    ) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]

    return {
        "gpt4o_response": gpt4o_response,
        "mini_response": mini_response,
        "gpt4o_latency": gpt4o_latency,
        "mini_latency": mini_latency,
        "gpt4o_cost_estimate": gpt4o_cost_estimate,
    }


# ---------------------------------------------------------------------------
# Task 4 — Streaming chatbot with conversation history
# ---------------------------------------------------------------------------
def streaming_chatbot() -> None:
    """
    Run an interactive streaming chatbot in the terminal.

    Behaviour:
        - Streams tokens from OpenAI as they arrive (print each chunk).
        - Maintains the last 3 conversation turns in history.
        - Typing 'quit' or 'exit' ends the loop.

    Hints:
        - Keep a list `history` of {"role": ..., "content": ...} dicts.
        - Use stream=True in client.chat.completions.create() and iterate:
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                print(delta, end="", flush=True)
        - After each turn, append the assistant reply to history.
        - Trim history to the last 3 turns: history = history[-3:]
    """
    # TODO: enter while-loop, read user input, stream response, maintain history
    #raise NotImplementedError("Implement streaming_chatbot")
    from openai import OpenAI
    import os

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    history = []  

    print("Chatbot started (type 'quit' or 'exit' to stop)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["quit", "exit"]:
            print("Bye!")
            break

        # Thêm user message vào history
        history.append({"role": "user", "content": user_input})

        print("Bot: ", end="", flush=True)

        # Gọi streaming API
        stream = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=history,
            stream=True,
            max_tokens=200,
        )

        assistant_reply = ""

        # Stream từng token
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            print(delta, end="", flush=True)
            assistant_reply += delta

        print("\n")  # xuống dòng sau khi stream xong

        # Lưu response vào history
        history.append({"role": "assistant", "content": assistant_reply})

        # Giữ lại 3 turns gần nhất (1 turn = user + assistant)
        history = history[-6:]

# ---------------------------------------------------------------------------
# Bonus Task A — Retry with exponential backoff
# ---------------------------------------------------------------------------
def retry_with_backoff(
    fn: Callable,
    max_retries: int = 3,
    base_delay: float = 0.1,
) -> Any:
    """
    Call fn(). If it raises an exception, retry up to max_retries times
    with exponential backoff (base_delay * 2^attempt).

    Args:
        fn:          Zero-argument callable to execute.
        max_retries: Maximum number of retry attempts.
        base_delay:  Initial delay in seconds before the first retry.

    Returns:
        The return value of fn() on success.

    Raises:
        The last exception raised by fn() after all retries are exhausted.
    """
    # TODO: implement retry loop with exponential backoff
    # raise NotImplementedError("Implement retry_with_backoff")
    import time
    from typing import Any, Callable

    attempt = 0

    while True:
        try:
            return fn()  # gọi hàm

        except Exception as e:
            if attempt >= max_retries:
                raise  # hết retry → ném lỗi ra ngoài

            # tính delay: base_delay * 2^attempt
            delay = base_delay * (2 ** attempt)

            print(f"[Retry {attempt+1}] Error: {e} → retry in {delay:.2f}s")

            time.sleep(delay)

            attempt += 1


# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    """
    Run compare_models on each prompt in the list.

    Args:
        prompts: List of prompt strings.

    Returns:
        List of dicts, each being the compare_models result with an extra
        key "prompt" containing the original prompt string.
    """
    # TODO: iterate over prompts, call compare_models, add "prompt" key
    #raise NotImplementedError("Implement batch_compare")
    results = []

    for prompt in prompts:
        result = compare_models(prompt)  # gọi hàm đã làm ở Task 3
        
        result["prompt"] = prompt  # thêm prompt vào dict
        
        results.append(result)

    return results

# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:
    """
    Format a list of compare_models results as a readable text table.

    Args:
        results: List of dicts as returned by batch_compare.

    Returns:
        A formatted string table with columns:
        Prompt | GPT-4o Response | Mini Response | GPT-4o Latency | Mini Latency

    Hint:
        Truncate long text to 40 characters for readability.
    """
    # TODO: build and return a formatted table string
    #raise NotImplementedError("Implement format_comparison_table")
    def truncate(text: str, max_len: int = 40) -> str:
        text = str(text)
        return text if len(text) <= max_len else text[:max_len - 3] + "..."

    headers = [
        "Prompt",
        "GPT-4o Response",
        "Mini Response",
        "GPT-4o Latency",
        "Mini Latency"
    ]

    rows = []

    for r in results:
        rows.append([
            truncate(r.get("prompt", "")),
            truncate(r.get("gpt4o_response", "")),
            truncate(r.get("mini_response", "")),
            f"{r.get('gpt4o_latency', 0):.2f}",
            f"{r.get('mini_latency', 0):.2f}",
        ])

    # Tính độ rộng từng cột
    col_widths = [
        max(len(headers[i]), max(len(row[i]) for row in rows) if rows else 0)
        for i in range(len(headers))
    ]

    # Format 1 dòng
    def format_row(row):
        return " | ".join(
            row[i].ljust(col_widths[i]) for i in range(len(row))
        )

    # Build table
    lines = []
    lines.append(format_row(headers))
    lines.append("-+-".join("-" * w for w in col_widths))

    for row in rows:
        lines.append(format_row(row))

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Entry point for manual testing
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_prompt = "Explain the difference between temperature and top_p in one sentence."
    print("=== Comparing models ===")
    result = compare_models(test_prompt)
    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n=== Starting chatbot (type 'quit' to exit) ===")
    streaming_chatbot()
