n=int(input("Enter the table u want: "))

table=[n*i for i in range(1,11)]
print(table)

with open("chapter12PS/table.txt","a") as f:
    f.write(str(table) + "\n")