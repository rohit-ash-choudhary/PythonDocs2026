"""an=['cat','dog','cherry','test']

for i in  an:
    print(i,len(i))
"""


users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}
for user, status in users.copy().items():         
        if status=='inactive':
            del users[user]

active_user={}


for user, status in users.copy().items():
        if status=='active':
            active_user[user]=status

print(active_user)

"""
# Create a sample collection
users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}

# Strategy:  Iterate over a copy
for user, status in users.copy().items():
    if status == 'inactive':
        del users[user]

# Strategy:  Create a new collection
active_users = {}
for user, status in users.items():
    if status == 'active':
        active_users[user] = status
print(active_users)"""
