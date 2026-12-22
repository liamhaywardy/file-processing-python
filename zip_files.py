import zipfile, os
with zipfile.ZipFile("archive.zip", "w") as z:
    for f in os.listdir("."):
        if f.endswith(".txt"):
            z.write(f)
