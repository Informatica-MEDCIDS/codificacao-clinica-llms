template = """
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
Please, follow the format in the example precisely.
Consider each of the following ICD-10 code descriptions and evaluate if there are any related mentions in the case note.
{code_descriptions}
"""

template2 = """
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
Please, follow the format in the example precisely without skipping any code. 
Make sure to give the response in the exact same format as in the example.
Do not group responses for different code descriptions, for example saying "All other codes: No".
Give the response for each code description separately as given in the example. 
Consider each of the following ICD-10 code descriptions and evaluate if there are any related mentions in the case note.

{code_descriptions}
"""


template3 = """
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

template4 = """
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
Consider each of the following ICD-10 code descriptions and evaluate if there are any related mentions in the case note with at least a 4% probability.
Follow the format in the example precisely.

{code_descriptions}
"""


template5 = """
Task: Determine whether the following medical case note contains any mention, direct or indirect, of a condition described by the ICD-10-CM Code Description:
ICD-10-CM Description: {code_description}

Instructions:
- Carefully analyze the case note for terminology, synonyms, clinical indicators, or inferred conditions related to the ICD-10-CM code description.
- Do not forget to check if there is a relation between the case note and the ICD-10-CM code description.
- Return a clear Yes or No answer.

Case Note:
{note}

Output format:
- Answer: Yes / No
"""
