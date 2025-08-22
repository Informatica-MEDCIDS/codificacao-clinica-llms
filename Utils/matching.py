import simple_icd_10_cm as cm
import random 

target = [": No",": Yes",":** No",":** Yes","No","Yes","Unclear"]
patterns = ["{code_description}: Yes","{code_description}:** Yes","{code_description}:\nYes","{code_description}\nYes"]
prob = [0.01, 0.2 , 0.1, 0.05, 0.025, 0.0125, 0.01]

def matching_simple_patterns(txt,lst):

    cnt = 0
    result = []

    for x in txt:
        #if x.find(": ")!=-1 or x.find(":** ")!=-1:
        for i in range(0,len(target)):
            if(x.find(target[i])!=-1):
                if(i%2==1): #YES
                    result.append(lst[cnt])
                cnt += 1
                break
    
    assert(cnt==len(lst))



def matching_long_patterns(txt,lst):
    result = []
    for code in lst:
        for pattern in patterns:
            if(txt.find(pattern.format(code_description=cm.get_description(code)))!=-1 or
               txt.find(pattern.format(code_description=code))!=-1):
                result.append(code)
                break 
    return result    

def matching_probability_patterns(txt,lst,depth):

    result = []
    for code in lst:
        ok = False
        for pattern in patterns:
            if(txt.find(pattern.format(code_description=cm.get_description(code)))!=-1 or
               txt.find(pattern.format(code_description=code))!=-1):
                result.append(code)
                ok = True
                break 
        if not ok:
            if(random.random()<=prob[depth]):
                result.append(code)

    return result          