from groq import Groq
import simple_icd_10_cm as cm
from queue import Queue
import Utils.prompt as prompt

client = Groq(api_key="")
target = [": No",": Yes",":** No",":** Yes"]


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

def query_llm(content,lst):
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

    cnt = 0
    result = []
    
    try:
        for x in tmp:
            for i in range(0,len(target)):
                if(x.find(target[i])!=-1):
                    if(i%2==1): #YES
                        result.append(lst[cnt])
                    cnt += 1
                    break
        assert(cnt==len(lst))

    except:

        print("-------"*10)
        print(lst)
        print("-------"*10)
        for x in tmp:
            print(x)        

    return result

def main():

    txt = input()

    q = Queue()
    q.put("ROOT")

    answer = []

    while not q.empty():
        node_code = q.get()

        if(node_code!="ROOT" and cm.is_leaf(node_code)):
            answer.append(node_code)
        else:
            lst, codes = get_codes(node_code)
            content = prompt.template.format(note=txt,code_descriptions=codes)
            discovered = query_llm(content,lst)

            for x in discovered:
                q.put(x)
                print(x,": ",cm.get_description(x))

    print(answer)