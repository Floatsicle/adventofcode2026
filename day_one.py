data="""
theres a thousand lines of just 3 digit numbers, just pretend they are here
"""

nums = [int(line) for line in data.split()]
print(nums)

num_dict={}
for i, num in enumerate(nums):
    if num not in num_dict:
        num_dict[num]=1
    else:
        num_dict[num]+=1

ranked = sorted(num_dict, key=num_dict.get, reverse=False)

print(ranked[0]*ranked[1]*ranked[2])
