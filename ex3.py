import groq as groq
[prompt]= groq.template("prompt");
if __name__ == "__main__":
    data = {
        "prompt": "Tell me a joke about programmers."
    }
    result = prompt(data)
    print("Prompt Result:", result)