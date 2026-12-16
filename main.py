import os
s = "Sorry I missed the 9 AM call: my toddler hid my phone in the toilet tank at 8:57, and I refuse to fish for a standup."
print(s)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(s + "\n")
