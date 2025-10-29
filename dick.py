my_d = {}
def dictAdd():
    try:
        a = input("Введите анг слово: ")
        b = input("Введите ру слово: ")
    except:
        print("Вы ввели число нужно только слово")    
    my_d[a]=b
    return my_d

def dictTest(user):
    b = dictAdd()
    

print(dictAdd())