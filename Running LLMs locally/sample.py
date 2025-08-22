import ollama
import simple_icd_10_cm as cm

txt = input()

content = """
[Case note]:
{note}
[Example]:
<example prompt>
Gastro-esophageal reflux disease
Enteropotosis

<response>
Gastro-esophageal reflux disease: Yes, Patient was prescribed omeprazole.
Enteropotosis: No.

[Task]:
Consider each of the following ICD-10 code descriptions and evaluate if there are any related mentions in the case note.
Follow the format in the example precisely.

{code_descriptions}
"""

codes = ""
for c in cm.chapter_list:
    if(codes!=""):
        codes += '\n'
    codes += c.description

content = content.format(note=txt,code_descriptions=codes)

print("-"*60)
print(content)
print("-"*60)
print("\n")

ans = ollama.chat(
    model='deepseek-r1:8b',
    messages=[
        {"role":"user",
            "content":content
        }
        ]
)

print(ans['message']['content'])