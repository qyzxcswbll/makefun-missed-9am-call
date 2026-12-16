import os
line = "Sorry I missed the 9 AM call — I joined on time, camera on, and spent 11 minutes politely nodding through a toddler's piano lesson I had no business attending, because hanging up felt ruder than missing work."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
print(line)
