# export.py
import pyperclip, os, glob

# created by AI (but is fine because it's only for quality of life of queries), the rest was written by me
files_list = glob.glob("**/*", recursive=True)
files = "\n\n".join(open(f, errors="ignore").read() for f in files_list if os.path.isfile(f))
pyperclip.copy(files)
print("Copied to clipboard")