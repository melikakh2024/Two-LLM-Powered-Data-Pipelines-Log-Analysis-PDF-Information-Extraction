import json
import ollama
from main import Log,LogEval
from pathlib import Path

# with open("log.json", "r", encoding="utf-8") as f:
#     content = json.load(f)

files=Path(".").glob("*.json")
with open ("all.jsonl", "w") as f:
    # for index, value in enumerate(content):
    for i in files:
        with open (i,"r") as f2:
            content_pyobj=json.load(f2)
            response = ollama.chat(
                model="llama3.2",
                messages=[
                    {
                        "role": "system",
                        "content": "you are  data engineer assistant "
                    },
                    {
                        "role": "user",
                        "content": f"Analyze this log and briefly explain the problem:\n{content_pyobj}"
                    }
                ],
                format=LogEval.model_json_schema(),
            )

            # print(response["message"]["content"])

            resp_ollama=response["message"]["content"]

            json.dump(json.loads(resp_ollama),f)
            f.write("\n")
            # print(type(resp_ollama))
            # print(resp_ollama)
            # print(type(json.loads(resp_ollama)))
            # print(type(response))