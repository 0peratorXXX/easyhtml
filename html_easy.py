cont = []
rep = True

pagTi = input("Page title: ")
while rep == True:
    print('''OPTIONS
Add:
 - heading [H]
 - bold [B]
 - paragraph [P]
 - image [I]
Veiw:
 - code [C]
 - preview [V]''')
    pick = input("Which fuction would you like? : ").upper()
    if pick == "H":
        contents = input("Contents: ")
        cont.append("<h1>" + contents + "</h1>") 
    elif pick == "B":
        contents = input("Contents: ")
        cont.append("<h4>" + contents + "</h4>")
    elif pick == "P":
        contents = input("Contents: ")
        cont.append("<p>" + contents + "</p>")
    elif pick == "I":
        contents = input("Contents: ")
        cont.append(r'<img src="' + contents + r'">')
    elif pick == "C":
        contFH = '''
        '''.join(cont)
        html = (f'''
<!DOCTYPE html>
<html>
    <head>
        <title>{pagTi}</title>
    </head>
    <body>
        {contFH}
    </body>
</html>
''')
        print(html)
    elif pick == "V":
        pass
    else:
        print("not found")

