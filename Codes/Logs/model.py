import json
from main import Log,LogEval
li_obj=[]
li_error=[]
# for index,value in enumerate(content):
with open ("all.jsonl", "r") as f:
    for index,j in enumerate(f):
        try:
                # obj=Log(**value)
                # li_obj.append(obj)
                logeval=LogEval.model_validate_json(j)
                li_obj.append(logeval)
                # print(type(logeval))

        except ValidationError as ex:
                li_error.append(ex.errors())
                # print(type(li_error[0]))
                # print(str(li_error[0]))
                # print(ex.errors())
                print(f"Error in {index}th content of log happened that is {ex}")


    with open("error.txt", "w") as f1:
        json.dump(li_error,f1)

    # dic_f=[]
    with open("clean.txt","w") as f2:
        for i in li_obj:
        #     dic_f.append(i.model_dump(mode='json'))
        # json.dump(dic_f,f2)
            json.dump(i.model_dump(mode='json'),f2)
            f2.write("\n")