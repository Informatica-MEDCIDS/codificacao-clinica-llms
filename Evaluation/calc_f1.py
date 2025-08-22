import simple_icd_10_cm as cm
import pandas as pd
import sklearn.metrics as sk
import os


def rng(t):
   t = t.upper()
   for c in cm.chapter_list:
    s = c.description
    l = s.find('(')
    r = s.find(')')
    code = s[l+1:r]
    x = code[:3]
    y = code[4:]
    if(x<=t<=y):
        return code
   assert(False)

mp_real = dict()

with open("../Dataset/test/testD.tsv") as f:
  while(True):
    l = f.readline()
    if(not l):
      break
    ls = l.split()
    if ls[0] not in mp_real:
        mp_real[ls[0]] = set()
    mp_real[ls[0]].add(rng(ls[1][:3]))

df = pd.read_csv("chapter_data.csv")

chp = []
for c in cm.chapter_list:
   tmp = []
   s = c.description
   l = s.find('(')
   r = s.find(')')
   code = s[l+1:r]
   chp.append(code)


real = []
pred = []

for (id,f) in enumerate(os.listdir("../Dataset/test/text_files_en2")):
    i = f.find(".txt")
    name = f[:i]
    
    tmp_real = []
    tmp_pred = []

    for (j,c) in enumerate(chp):
        tmp_pred.append(df.iloc[id][j+1])
        if(c in mp_real[name]):
           tmp_real.append(1)
        else:
           tmp_real.append(0)

    real.append(tmp_real)
    pred.append(tmp_pred)

    #print(real)
    #print(pred)

macro = sk.f1_score(real,pred,average='macro',zero_division=1)
micro = sk.f1_score(real,pred,average='micro',zero_division=1)

print(f"MACRO: {macro}")
print(f"MICRO: {micro}")