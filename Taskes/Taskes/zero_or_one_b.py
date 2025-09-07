import re
a=('a','ab','abbbb','b','xy','ba','xby','baxy','abbxy')
for i in a:
    if re.search("ab{0,1}",i):
        print(i,"match")
    else:
        print(i,"not match")
