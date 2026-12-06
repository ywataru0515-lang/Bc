import json,base64,re,sys
out=sys.argv[1];s=''
for f in sys.argv[2:]:
    t=json.load(open(f))[0]['text'];s+=re.match(r'^"([A-Za-z0-9+/=~]*)"',t).group(1).rstrip('~')
print(len(s));open(out,'wb').write(base64.b64decode(s))
