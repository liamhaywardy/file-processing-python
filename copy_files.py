import shutil, glob
for f in glob.glob("*.txt"):
    shutil.copy(f, "backup/")
