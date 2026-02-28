
#To show short form of data
import reprlib

print(reprlib.repr(set("ancdefghijklmnopqrst")))



# to good print not ugly view 

data="w4ou34909r9090409903590345-0"
import pprint
pprint.pprint(data)

# too look paragraph code
import textwrap
text="textwrap  Format Long TextUsed in:ChatbotsReport generationEmailsCLI tools"
print(textwrap.fill(text, width=40))
