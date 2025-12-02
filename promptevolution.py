import groq as gr ;
demo = ["apple", "banana", "cherry"]
for item in demo:
    print(item)
tmpl = gr.template("demo")
if __name__ == "__main__":
    data = {
        "demo": demo
    }
    result = tmpl(data)
    print("Demo Result:", result)
