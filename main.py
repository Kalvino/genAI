from ollama import Client

def main():
    # Initialize the client (connects to your local Ollama instance)
    client = Client()
    model_name = "qwen2.5-coder:7b"
    
    # Store the conversation history to maintain context
    messages = []
    
    print(f"🤖 Chat initialized with {model_name}. Type 'exit' to quit.\n")
    
    while True:
        # 1. Get user input
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ['exit', 'quit']:
            print("Goodbye!")
            break
            
        # 2. Append user message to history
        messages.append({"role": "user", "content": user_input})
        
        print("AI: ", end="", flush=True)
        
        # 3. Stream the response from the model
        response_stream = client.chat(
            model=model_name,
            messages=messages,
            stream=True
        )
        
        # 4. Print chunks as they arrive and collect full response
        full_response = ""
        for chunk in response_stream:
            content = chunk["message"]["content"]
            print(content, end="", flush=True)
            full_response += content
            
        print("\n") # New line after stream ends
        
        # 5. Append AI's response to history for memory
        messages.append({"role": "assistant", "content": full_response})

if __name__ == "__main__":
    main()

