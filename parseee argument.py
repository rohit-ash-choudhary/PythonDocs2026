import argparse

parser=argparse.ArgumentParse(
    prog='top',
    description='Show top lines from each file'
    
    )



parser.add_argument('filenames', nargs='+')
