
files = [
    "file1.txt",
    "file2.txt",
    "file3.txt",
    "file4.txt",
    "file5.txt",
]

with open("merged.txt", "w") as output:
    for filename in files:
        with open(filename, "r") as file:
            content = file.read()
            output.write(content + "\n")

print("All 5 files merged successfully!")
