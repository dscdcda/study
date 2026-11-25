f=open("D:/PythonProject/学习/文件读取.txt","r",encoding="utf-8")
#print(f.read().count("python"))    #第一种方法文件读取
count=0
for line in f:
    line=line.strip()          #把这一行文字前后的空格换行删掉
    words=line.split()   #按空格分开，分成一个个单词放到列表words里
    for word in words:
       word=word.strip(".,")
       word=word.lower()
       if word=="python":
           count+=1
print(count)
f.close()