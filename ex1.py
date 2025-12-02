from groq import Groq;
loads= Groq.template("loads");
def main():
    data = {
        "loads": [10, 20, 30, 40, 50]
    }
    result = loads(data)
    print("Loads:", result)
    return result
if __name__ == "__main__":
    main()

