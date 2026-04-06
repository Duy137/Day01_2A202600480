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
from dotenv import load_dotenv

# Đọc các biến môi trường từ file .env vào os.environnement
load_dotenv()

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

    # Bắt đầu thực hiện TODO: import OpenAI, khởi tạo client
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Đo thời gian trước khi gọi API
    start_time = time.time()
    
    # Gọi hàm hoàn thành hội thoại từ API
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )
    
    # Ghi nhận thời gian sau khi nhận kết quả
    end_time = time.time()
    latency = end_time - start_time
    
    # Lấy text kết quả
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
    # raise NotImplementedError("Implement call_openai_mini")

    # Tận dụng hàm call_openai bằng cách đổi mô hình
    return call_openai(
        prompt=prompt,
        model=OPENAI_MINI_MODEL,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )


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
    # raise NotImplementedError("Implement compare_models")

    # Yêu cầu model gpt-4o xử lý
    gpt4o_response, gpt4o_latency = call_openai(prompt)
    
    # Yêu cầu model gpt-4o-mini xử lý
    mini_response, mini_latency = call_openai_mini(prompt)
    
    # Tính chi phí dựa trên số tokens của gpt-4o nhận được
    estimated_tokens = len(gpt4o_response.split()) / 0.75
    gpt4o_cost_estimate = (estimated_tokens / 1000.0) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
    
    # Đóng gói và trả về dict so sánh theo yêu cầu của bài toán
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
    # raise NotImplementedError("Implement streaming_chatbot")

    # Import OpenAI và khởi tạo client
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Tạo list lưu trữ lịch sử tin nhắn
    history = []
    
    # Vòng lặp nhận dữ liệu của nguời dùng liên tục cho đến khi thoát
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            break
            
        # Kiểm tra điều kiện thoát (khi người dùng gõ chuỗi quit, exit thì thoát vòng chat)
        if user_input.lower() in ['quit', 'exit']:
            break
            
        # Thêm text của user vào lịch sử cuộc trò chuyện
        history.append({"role": "user", "content": user_input})
        
        # Gọi API kèm cấu hình stream = True
        print("Assistant: ", end="", flush=True)
        try:
            stream = client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=history,
                stream=True,
            )
            
            # Xử lý text nhận được bằng vòng lặp và cập nhật kết quả từng chunk
            assistant_reply = ""
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                print(delta, end="", flush=True)
                assistant_reply += delta
            print()
            
            # Cập nhật kết quả vào danh sách tin nhắn
            history.append({"role": "assistant", "content": assistant_reply})
            
            # Lấy 3 turns gần nhất
            if len(history) > 6:
                history = history[-6:]
                
        except Exception as e:
            print(f"\nError from API: {e}")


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

    # Khởi tạo số lần thử
    attempt = 0
    
    # Vòng lặp retry
    while True:
        try:
            # Hãy thử gọi hàm cung cấp
            return fn()
        except Exception as e:
            # Kiểm tra nếu vượt quá số lần retry thì throw lỗi cuối
            if attempt >= max_retries:
                raise e
            
            # Tiếp tục bằng cách sleep theo base_delay
            time.sleep(base_delay * (2 ** attempt))
            
            # Tăng lần thử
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
    # raise NotImplementedError("Implement batch_compare")

    # Lưu lại tổng kết quả
    results = []
    
    # Duyệt qua các item do người dùng truyền vào
    for prompt in prompts:
        # Thực hiện việc so sánh kết quả
        result_dict = compare_models(prompt)
        
        # Gắn prompt hiện tại vào dictionary kết quả và cập nhật nó vào list
        result_dict["prompt"] = prompt
        results.append(result_dict)
        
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
    # raise NotImplementedError("Implement format_comparison_table")

    # Định nghĩa cấu trúc header bảng
    header = f"{'Prompt':<40} | {'GPT-4o Response':<40} | {'Mini Response':<40} | {'GPT-4o Latency':<15} | {'Mini Latency':<15}"
    separator = "-" * len(header)
    
    # Khởi tạo list text sẽ xuất theo từng dòng một
    lines = [header, separator]
    
    def truncate(text: str, length: int = 40) -> str:
        # Cắt ngắn chuỗi đi nếu độ dài vượt quá giới hạn và thay \n để hiển thị bảng ổn
        clean_text = text.replace('\n', ' ')
        return clean_text[:length-3] + "..." if len(clean_text) > length else clean_text

    # Duyệt danh sách các giá trị dict và trích xuất dữ liệu
    for res in results:
        p_str = truncate(res.get('prompt', ''), 40)
        gpt_str = truncate(res.get('gpt4o_response', ''), 40)
        mini_str = truncate(res.get('mini_response', ''), 40)
        gpt_lat = res.get('gpt4o_latency', 0.0)
        mini_lat = res.get('mini_latency', 0.0)
        
        # Tách theo dòng theo từng key
        row = f"{p_str:<40} | {gpt_str:<40} | {mini_str:<40} | {gpt_lat:<15.4f} | {mini_lat:<15.4f}"
        lines.append(row)
        
    # Nối từng dòng thành text multi-lines dùng \n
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
