# md -> noteに貼るブロックJSON
import re,json
s=open('note_draft_20261219.md').read()
title=s.split('\n',1)[0][2:]; L=s.split('\n---\n',1)[1].split('\n')
B=[]
def inl(t):
    o=[];i=0
    for m in re.finditer(r'\[([^\]]+)\]\((\S+?)\)|\*\*(.+?)\*\*|(https?://\S+)',t):
        if m.start()>i:o.append([t[i:m.start()]])
        if m[1]:o.append([m[1],'a',m[2]])
        elif m[3]:o.append([m[3],'b'])
        else:o.append([m[4],'a',m[4]])
        i=m.end()
    if i<len(t):o.append([t[i:]])
    return o
for l in L:
    l=l.rstrip()
    if l=='---' or not l: 
        if B and B[-1]['t']!='e':B.append({'t':'e'})
    elif l.startswith('### '):B.append({'t':'h3','c':inl(l[4:])})
    elif l.startswith('## '):B.append({'t':'h2','c':inl(l[3:])})
    elif l.startswith('!['):B.append({'t':'img','f':re.search(r'/([^/]+)\)$',l)[1]})
    elif l.startswith('キャプション：'):B[-1]['cap']=l[7:]
    elif l.startswith('- '):
        if B[-1]['t']!='ul':B.append({'t':'ul','i':[]})
        B[-1]['i'].append(inl(l[2:]))
    else:
        if l.startswith('ひと工夫：'):
            B.append({'t':'p','c':[['ひと工夫：','b']]+inl(l[5:])})
        else:B.append({'t':'p','c':inl(l)})
R=[]
for i,b in enumerate(B):
    if b['t']=='e':
        if not R or i==len(B)-1:continue
        if R[-1]['t'] in('h2','h3','img','ul') and B[i+1]['t'] not in('h2','h3'):continue
        if R[-1]['t'] in('img','h2','h3') or B[i+1]['t'] in('img','ul'):continue
    R.append(b)
txt=lambda b:''.join(x[0] for x in b['c'])
n=0
for a,b in zip(R,R[1:]):
    if a['t']==b['t']=='e' or (a['t'] in('h2','h3','img') and b['t']=='e') or (a['t']=='e' and b['t']=='img'):print('NG余白',a,b)
for b in R:
    if b['t']=='p':
        t=txt(b);n+=len(t)
        if 'http' in t:continue
        if t.count('。')>1 or len(t)>50 or t.count('、')>2:print('NG',len(t),t)
        elif len(t)>35 and 'a' not in str([x[1:] for x in b['c']]):print('35超',len(t),t)
    if b['t']=='ul':
        for i in b['i']:
            t=''.join(x[0] for x in i);n+=len(t)
            if len(t)>30:print('NG項目',len(t),t)
print(title,len(title),n,[x['t'] for x in R].count('img'))
json.dump({'title':title,'b':R},open('blocks.json','w'),ensure_ascii=False,separators=(',',':'))
