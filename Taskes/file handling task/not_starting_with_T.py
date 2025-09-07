file=open('story.txt','r')
count=0
for line in file:
    if not line.startswith('T'):
        count+=1
file.close()
print("Total number of lines not starting with 'T':",count)