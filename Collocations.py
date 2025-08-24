#!/usr/bin/env python
# coding: utf-8

# # Reading the document

# In[1]:


import docx
doc = docx.Document('TEXT (1).docx')
fullText = []
for para in doc.paragraphs:
    fullText.append(para.text)
Text = ' '.join(fullText)


# # Getting rid of the unnecessary symbols

# In[2]:


Fin_cont = []
table = str.maketrans(dict.fromkeys('.,/\()-'))
Int = Text.split(' ')
for i in Int:
    i = i.translate(table)
    Fin_cont.append(i)
print(Fin_cont)


# # Clearing Articles

# In[3]:


Del_list = ['the', 'a', 'an']
Cl_con = []
for i in Fin_cont:
    if i.lower() in Del_list:
        continue
    else:
        Cl_con.append(i)
        
        
print(Cl_con)


# # Verbs (collecting - DO NOT RUN)

# In[111]:


from bs4 import BeautifulSoup
import requests
V_list = []

r = requests.get('https://englishvocabs.com/verbs/1000-verb-list-past-and-past-participle-v1-v2-v3-list/')
soup = BeautifulSoup(r.content, 'html.parser')
for row in soup.findAll("tr"):
    for part in row:
        for word in part:
            V_list.append(str(word))

TC_Verb_list = V_list[3:]

CL_Verb_list = []
count = 3
temp = []
for word in TC_Verb_list:
    if count % 3 == 0:
        for letter in word:
            temp.append(letter)
        new_temp = temp[3:]
        del new_temp[-4:]
        out = ''.join(new_temp)
        CL_Verb_list.append(out)
        temp = []
    else:
        CL_Verb_list.append(word)
    count +=1

Verb_list = []
for word in CL_Verb_list:
    if word not in Verb_list:
        Verb_list.append(word)
    else:
        continue
        
print(Verb_list)


# In[113]:


base_URL = 'https://pasttenses.com/verbs-list/'
current_URL = None

for page in range(1,1094):
    current_URL = base_URL + f"{page}"
    V_list = []
    r = requests.get(current_URL)
    soup = BeautifulSoup(r.content, 'html.parser')
    for row in soup.findAll("tr"):
        for part in row:
            for word in part:
                V_list.append(str(word))
                
                
TC_V_list = V_list[4:]

CL_V_List = []
temp = []
wo = []
fi = []
for word in TC_V_list:
    if word[0] == '<':
        for letter in word[::-1]:
            temp.append(letter)
        del temp[:4]
        for i in temp:
            if i == '>':
                break
            else:
                wo.append(i)
                
        for l in wo[::-1]:
            fi.append(l)
        out = ''.join(fi)
        CL_V_List.append(out)
        fi = []
        temp = []
        wo = []
    else:
        CL_V_List.append(word)

        
for word in CL_V_List:
    if word not in Verb_list:
        Verb_list.append(word)
    else:
        continue


# In[145]:


# Сначала берем те, что до слэша, а потом все те, что после него
temp = []
for i in range(len(Verb_list)):
    for let in Verb_list[i]:
        if let == '/':
            print(Verb_list[i], i)
            for m in Verb_list[i]:
                if m == '/' or m == ' ':
                    out = ''.join(temp)
                    break
                    
                else:
                    temp.append(m)
                
        else: 
            continue
            


# In[114]:


import docx
document = docx.Document()
for word in Verb_list:
    document.add_paragraph(word)
document.save('Verbs_1.docx')


# In[132]:


doc = docx.Document('Verbs_1.docx')
fullText = []
for para in doc.paragraphs:
    fullText.append(para.text)


# In[141]:


fullText[96]


# In[143]:


for i in range(len(fullText)):
    for let in fullText[i]:
        if let == '/':
            print(fullText[i])


# # Adverbs

# In[22]:


adv_end = ['LY']
adv_word = ['EARLY', 'FAST', 'HARD', 'HIGH', 'LATE', 'NEAR', 'STRAIGHT', 'WRONG', 'WELL', 'BAD']
adv_list = {}


temp = []
word_list = {}
pos = 0
for word in Cl_con:
    if word.upper() in adv_word:
        adv_list[pos] = word
    else:
        for letter in range(len(word)):
            if len(word) == 1:
                continue
            else:
                fi = word[len(word)-2]
                temp.append(fi)
                se = word[len(word)-1]
                temp.append(se)
                fin = ''.join(temp)
                word_list[pos] = fin
                temp = []
            break
    pos += 1
print(word_list)


for pos,end in word_list.items():
    if end.upper() in adv_end:
        print(f'THESE ARE ADVERBS IN THE TEXT: {Cl_con[pos]}')


# # Number of words

# In[34]:


Dict = {}
for i in Fin_cont:
    if i not in Dict:
        Dict[i] = 1
    else:
        Dict[i] += 1
        
print(Dict)


# # Collocations (kinda)

# In[35]:


WDict = {}
for i in range(len(Fin_cont)):
    L1 = []
    L2 = []
    L3 = []
    if i == 0:
        W1 = Fin_cont[i]
        W2 = Fin_cont[i+1]
        #if (W2 == 'the') or (W2 == 'The'):
            
        L1.append(W1)
        L1.append(W2)
        FW = " ".join(L1)
    elif i == len(Fin_cont)-1:
        W1 = Fin_cont[i-1]
        W2 = Fin_cont[i]
        L2.append(W1)
        L2.append(W2)
        FW = " ".join(L2)
    else:
        W1 = Fin_cont[i]
        W2 = Fin_cont[i+1]
        L3.append(W1)
        L3.append(W2)
        FW = " ".join(L3)
    
    
    if FW not in WDict:
        WDict[FW] = 1
    else:
        WDict[FW] += 1   
        
        
c_1 = 0
for key, i in WDict.items():
    c_1 +=1

c_2 = 0
for key, i in WDict.items():
    c_2 +=1
    if c_2 == c_1:
        WDict[key] -= 1        



WDict_sorted = sorted(WDict, key=WDict.get, reverse=True)
for i in WDict_sorted:
    print(i, WDict[i])


# In[85]:


a = 'abc'
for i in a[::-1]:
    print(i)


# In[110]:


for i in range(1,5):
    print(i)


# In[ ]:




