import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

# ---------------------------------------------------------
# Local Tools (Python Functions)
# ---------------------------------------------------------
def get_weather(location: str) -> str:
    """Mock weather API."""
    print(f"[TOOL EXECUTION] get_weather called with location='{location}'")
    mock_data = {
        "Tokyo": "Sunny, 22°C",
        "New York": "Rainy, 15°C",
        "London": "Cloudy, 12°C"
    }
    return mock_data.get(location, "Unknown weather for this location.")

def calculate_math(expression: str) -> str:
    """Basic safe math calculator."""
    print(f"[TOOL EXECUTION] calculate_math called with expression='{expression}'")
    try:
        # Very basic safe eval for demo purposes
        allowed_chars = set("0123456789+-*/(). ")
        if not all(c in allowed_chars for c in expression):
            return "Error: Invalid characters in math expression."
        
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {e}"

# ---------------------------------------------------------
# Tool Definitions for OpenAI API
# ---------------------------------------------------------
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a specific location.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "The city name, e.g. Tokyo, New York."
                    }
                },
                "required": ["location"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculate_math",
            "description": "Calculate a mathematical expression safely.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The math expression to evaluate, e.g. '250 * 4'."
                    }
                },
                "required": ["expression"]
            }
        }
    }
]

def run_agent(prompt: str):
    if not openai:
        print("OpenAI not installed.")
        return
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY not set.")
        return

    openai.api_key = api_key
    
    messages = [
        {"role": "system", "content": "You are a helpful assistant with access to tools. Use them when needed to answer the user's questions."},
        {"role": "user", "content": prompt}
    ]
    
    print("[*] Sending initial request to LLM...")
    
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )
        
        message = response.choices[0].message
        
        # Check if the model wants to call a tool
        if message.tool_calls:
            messages.append(message)
            
            for tool_call in message.tool_calls:
                function_name = tool_call.function.name
                arguments = json.loads(tool_call.function.arguments)
                
                print(f"[*] LLM requested tool: {function_name}({arguments})")
                
                # Execute the local function
                if function_name == "get_weather":
                    function_response = get_weather(arguments.get("location"))
                elif function_name == "calculate_math":
                    function_response = calculate_math(arguments.get("expression"))
                else:
                    function_response = "Error: Unknown function."
                    
                # Append tool response to messages
                messages.append({
                    "tool_call_id": tool_call.id,
                    "role": "tool",
                    "name": function_name,
                    "content": function_response
                })
                
            print("[*] Sending tool results back to LLM for final answer...")
            
            second_response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages
            )
            
            final_answer = second_response.choices[0].message.content
            print("\n==================================================")
            print("                   FINAL ANSWER")
            print("==================================================")
            print(final_answer)
            
        else:
            print("[*] No tools required by LLM.")
            print("\n==================================================")
            print("                   FINAL ANSWER")
            print("==================================================")
            print(message.content)
            
    except Exception as e:
        print(f"AI Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="CLI Tool Integration Agent")
    parser.add_argument("--prompt", type=str, required=True, help="User question that might require tools")
    args = parser.parse_args()

    print(f"[*] Prompt: '{args.prompt}'\n")
    run_agent(args.prompt)

if __name__ == "__main__":
    main()
