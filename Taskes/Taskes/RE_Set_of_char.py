import re
a = 'TherewasaKINGbornin1957'
b = re.findall('[^a-zA-Z0-9]', a)
if b:
    print("String has invalid characters:", b)
else:
    print("String contains only allowed characters (a-z, A-Z, 0-9)")