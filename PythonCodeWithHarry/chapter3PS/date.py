from datetime import date

letter='''Dear <Name>
You are selected
<Date>'''


name=input("Enter Your name ")
today=str(date.today())

print(letter.replace("<Name>",name).replace("<Date>",today))
