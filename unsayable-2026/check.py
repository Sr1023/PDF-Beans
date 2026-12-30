import re,collections
C=[]
for l in open('cards.txt',encoding='utf8'):
    p=l.rstrip('\n').split('|'); assert len(p)==4,l
    w=p[2].split(','); assert len(w)==5 and len({x.lower() for x in w})==5,l
    C.append((p[0],p[1],w,p[3]))
    stop={'the','a','of','in','is','to','and','ii','new','big','with','no','at'}
    gt={t for t in re.findall(r"[\w']+",p[1].lower()) if t not in stop}
    for x in w:
        o=gt&set(re.findall(r"[\w']+",x.lower()))
        if o: print('OVERLAP',p[1],'<-',x)
    if len(p[3])>50: print('LONG',len(p[3]),p[1],p[3])
print(len(C),collections.Counter(c[0] for c in C))
print([k for k,v in collections.Counter(c[1].lower() for c in C).items() if v>1])
