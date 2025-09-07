file=open('story.txt','r')
count=0
for line in file:
    words=line.split()
    for word in words:
        if word.endswith('e'):
            count+=1
file.close()
print("Total number of words ending with 'e':",count)