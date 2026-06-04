word=input("Enter a string: ")
ch=input("Enter the character you want to search: ")
count=0
for i in word:
    if i==ch:
        count+=1
print("The number of times the character",ch, "appears in the string is ",count)
