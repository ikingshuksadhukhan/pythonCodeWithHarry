##write mode delete the whole text, then write

def generateTable(i):
    string=""
    for j in range(1,11):
        string+=f"{i}*{j} = {i*j}\n"
    with open(f"PythonCodeWithHarry/chapter9PS/table/table{i}.txt","w") as f: 
            f.write(string)
    # print()

for i in range(2,21):
    generateTable(i)
    
        
   