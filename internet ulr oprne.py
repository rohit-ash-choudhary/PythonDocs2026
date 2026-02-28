
from urllib.request import urlopen

with urlopen("https://docs.python.org/3/") as responce:
      for line in responce:
        line = line.decode()
        if 'org' in line:
            print(line.strip())

import math

print(math.sqrt(98))
