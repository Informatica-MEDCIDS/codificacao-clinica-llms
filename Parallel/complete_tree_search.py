from groq import Groq
import simple_icd_10_cm as cm
from queue import Queue
import Utils.prompt as prompt
from threading import Thread
from Utils.keys import key
import threading
from Utils.matching import matching_long_patterns

def get_codes(node):
    lst = []
    codes = ""

    if node=="ROOT":
        for c in cm.chapter_list:
            if(len(codes)>0):
                codes += '\n'
            codes += c.description
            lst.append(c.name)
    else: 
        for cname in cm.get_children(node):
            if(len(codes)>0):
                codes += '\n'
            codes += cm.get_description(cname)
            lst.append(cname)

    return (lst,codes)

def query_llm(content,lst,client):
    msg = client.chat.completions.create(
        messages=[
            {
                "role":"user",
                "content":content
            }
        ],
        model = "deepseek-r1-distill-llama-70b"
    )


    answer = msg.choices[0].message.content
    i = answer.find("</think>")

    info = answer[(i+10):]
    tmp = info.split('\n')
    result = []
    
    try:
        result = matching_long_patterns(answer,lst)
        

    except Exception as e:
        print(e)
        print("-------"*10)
        print(lst)
        print("-------"*10)
        for x in tmp:
            print(x)
        return result

    return result

def bfs_thr(q:Queue,answer,txt,key):
    print("+UP: ",threading.get_ident())
    while True:
        node_code = q.get()

        if(node_code!="ROOT" and cm.is_leaf(node_code)):
            answer.append(node_code)    
        else:
            lst, codes = get_codes(node_code)
            content = prompt.template3.format(note=txt,code_descriptions=codes)

            client = Groq(api_key=key)
            discovered = query_llm(content,lst,client)

            print("ID: ",threading.get_ident())
            for x in discovered:
                q.put(x)
                print(x,": ",cm.get_description(x))
        
        q.task_done()


def main():
    txt = input()
    q = Queue()
    q.put("ROOT")
    answer = []

    
    n = len(key)
    #n = 1
    
    for i in range(n):
        t = Thread(target=bfs_thr,args=(q,answer,txt,key[i]),daemon=True)
        t.start()

    q.join()
    print(answer)

main()