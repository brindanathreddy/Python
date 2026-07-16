#find duplicate file
files=['datawithbaraa.csv','datawithbaraa.csv','brindanath.wxv','carlos.tvs' , 'lara.docx', ]
for file in files:
    if files.count(file)>1:
        print(f"Duplicate file found: {file}")
        break
else:
    print("All files are unique.")