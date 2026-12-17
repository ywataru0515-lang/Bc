import re,sys
body=open('note_draft_20261217.md').read().split('---',1)[1].rsplit('---',1)[0]
for l in body.splitlines():
  t=l.strip()
  if not t or t.startswith(('[','#','キャプション')): continue
  t2=re.sub(r'^- ','',t)
  lim=30 if t.startswith('- ') else 50
  bad=[]
  if t2.count('。')>=2: bad.append('2文')
  if len(t2)>lim: bad.append(f'{len(t2)}字')
  if t2.count('、')>2: bad.append('読点')
  if bad: print(bad,t2)
