from groq import Groq
import simple_icd_10_cm as cm
from queue import Queue
import Utils.prompt as prompt
from threading import Thread
from Utils.keys import key
import Utils.chapter_guides as chapter_guides

def query_llm(content,client):
    msg = client.chat.completions.create(
        messages=[
            {
                "role":"user",
                "content":content
            }
        ],
        model = "deepseek-r1-distill-llama-70b",
        #model = "llama-3.3-70b-versatile",
        #model = "gemma2-9b-it",
        temperature = 0.0
    )

    answer = msg.choices[0].message.content

    i = answer.find("</think>")
    #i = 0

    info = answer[i:]

    if(info.find("Yes")!=-1 or info.find("yes")!=-1):
        return True

    return False

def bfs_thr(q:Queue,answer:set,txt,key):
    
    while True:
        node_code = q.get()

        if(node_code=="ROOT"):
            for x in chapter_guides.icd10cm_descriptions: 
                q.put(x)
        else:
            
            content = prompt.template.format(note=txt,
                                              code_descriptions=chapter_guides.icd10cm_descriptions[node_code])

            client = Groq(api_key=key)
            if query_llm(content,client):
                answer.add(node_code)    
        
        q.task_done()

def main():
    txt = input()
    q = Queue()
    REP = 1

    for i in range(0,REP):
        q.put("ROOT")

    answer = set()

    n = len(key)
    
    for i in range(n):
        t = Thread(target=bfs_thr,args=(q,answer,txt,key[i]),daemon=True)
        t.start()

    q.join()
    res = ""

    for s in answer:
        if res != "":
            res += " "
        res += s
    
    print(res)

    exit(0)

main()