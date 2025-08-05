MyList= []
while True:
    Action = input("Zadej akci")
    match Action:
        case "add":
            todo = input("zapiš aktivitu:") + "\n"
            MyFile = open("Aktivity.txt", 'r')
            MyList = MyFile.readlines()
            MyList.append(todo)
            MyFile.close()
            MyFile = open("Aktivity.txt", 'w')
            MyFile.writelines(MyList)
        case "Show":
            MyFile = open("Aktivity.txt", "r")
            MyList = MyFile.readlines()
            MyFile.close()
            for index, todo in enumerate(MyList):
                row = f"{index+1}-{todo} "
                print(row)
        case "delete":
            poradi = int(input("zadej radek aktivity"))
            poradi = poradi +1
            MyList.pop(poradi)
        case 'edit':
            poradi = int(input("zadej radek aktivity"))
            poradi = poradi + 1
            NewAktivita = input("Zadej novou aktivitu")
            MyList[poradi] = NewAktivita
        case "end":
            break





