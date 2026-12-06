import json
import ollama
import pydantic
from pydantic import ValidationError
from pypdf import PdfReader
from pydanpdf import Contract
from pathlib import Path

list_error=[]

pdf_files=Path(".").glob("*.pdf")
with open("success.jsonl", "w") as f1:
    for i in pdf_files:
        p=[]
        try:
            reader=PdfReader(i)
            for j in range(len(reader.pages)):
                pages=reader.pages[j]
                text_pages=pages.extract_text()
                if text_pages is None:
                    text_pages=""
                p.append(text_pages)

            text_final="\n".join(p)
            # # print(len(text_final))
            # # print(text_final)
            if text_final=="":
                raise Exception ("PDF contains no extractable text")

            response=ollama.chat(
                model="llama3.2",
                messages=[
                        {
                            "role": "system",
                            "content": "you should extract context of pdf and if you cannot find information return null"
                        },
                        {
                            "role": "user",
                            "content": f"extract content of {text_final}"
                        }
                    ],
                format= Contract.model_json_schema()

            )
            resp_lama=response["message"]["content"]
            # print(type(resp_lama))
            # Use Pydantic to validate the response



            f_response = Contract.model_validate_json(resp_lama)
            # print(type(f_response))
            # print(f_response)
            f1.write((f_response).model_dump_json())
            f1.write("\n")


        except ValidationError as ex:
            # print(f"one error {ex} and happen")
            # print({ex.errors()})

            list_error.append({
                "message": str(ex) ,
                "details": ex.errors(),
                "file":str(i)
            })


        except Exception as ex:
            # print(f"one error {ex} and happen")
            # print({ex.errors()})

            list_error.append({
                "message": str(ex) ,
                "file":str(i),
                "error_type":type(ex).__name__
            })

with open ("error.json","w") as f:
        json.dump(list_error,f,indent=2)