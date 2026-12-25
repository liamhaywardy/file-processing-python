import os
for root, _, files in os.walk("."):
    for f in files:
        p = os.path.join(root, f)
        if os.path.getsize(p) == 0:
            os.remove(p)
