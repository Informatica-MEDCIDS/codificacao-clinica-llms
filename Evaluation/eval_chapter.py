import simple_icd_10_cm as cm
import pandas as pd
import sklearn as sk
import os
import subprocess

cols = []

def get_list(result):
    ls = {}
    for c in cols:
        if(result.find(c)==-1):
            ls[c] = 0.0
        else:
            ls[c] = 1.0
    return ls

for c in cm.chapter_list:
    s = c.description
    l = s.find('(')
    r = s.find(')')
    cols.append(s[l+1:r])

df = pd.DataFrame(columns=cols)
cmd = "python3 ../Parallel/chapter_search.py < ../Dataset/test/text_files_en2/{file}"

for f in os.listdir("../Dataset/test/text_files_en2"):
    i = f.find(".txt")
    name = f[:i]
    
    result = subprocess.check_output(cmd.format(file=f), shell=True, text=True)
    print(result)

    tmp = get_list(result)
    print(tmp)

    df.loc[len(df)] = tmp

df.to_csv("chapter_data.csv")