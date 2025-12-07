import sys
import time

# It's very obvious I was not a good programmer when I originally wrote this. That first function is making me cringe.

def get_num(character):
    if character == "A":
        return 1
    if character == "B":
        return 2
    if character == "C":
        return 3
    if character == "D":
        return 4
    if character == "E":
        return 5
    if character == "F":
        return 6
    if character == "G":
        return 7
    if character == "H":
        return 8
    if character == "I":
        return 9
    if character == "J":
        return 10
    if character == "K":
        return 11
    if character == "L":
        return 12
    if character == "M":
        return 13
    if character == "N":
        return 14
    if character == "O":
        return 15
    if character == "P":
        return 16
    if character == "Q":
        return 17
    if character == "R":
        return 18
    if character == "S":
        return 19
    if character == "T":
        return 20
    if character == "U":
        return 21
    if character == "V":
        return 22
    if character == "W":
        return 23
    if character == "X":
        return 24
    if character == "Y":
        return 25
    if character == "Z":
        return 26
    else:
        return character

def get_char(number):
    if number == 1:
        return "A"
    if number == 2:
        return "B"
    if number == 3:
        return "C"
    if number == 4:
        return "D"
    if number == 5:
        return "E"
    if number == 6:
        return "F"
    if number == 7:
        return "G"
    if number == 8:
        return "H"
    if number == 9:
        return "I"
    if number == 10:
        return "J"
    if number == 11:
        return "K"
    if number == 12:
        return "L"
    if number == 13:
        return "M"
    if number == 14:
        return "N"
    if number == 15:
        return "O"
    if number == 16:
        return "P"
    if number == 17:
        return "Q"
    if number == 18:
        return "R"
    if number == 19:
        return "S"
    if number == 20:
        return "T"
    if number == 21:
        return "U"
    if number == 22:
        return "V"
    if number == 23:
        return "W"
    if number == 24:
        return "X"
    if number == 25:
        return "Y"
    if number == 26:
        return "Z"
    else:
        return number
    

def shift(char, key):
    char = char.upper()
    num = get_num(char)
    try:
        num += key
        while num > 26:
            num -= 26
        while num < 1:
            num += 26
        char = get_char(num)
    except:
        time.sleep(0)
    return char

def shift_str(string, key):
    try:
        repeat = True
        count = 0
        output = ""
        while repeat == True:
            output += shift(string[count], key)
            count += 1
    except:
        return output


try:
    word_list_file = open("list of words.txt", "r")
    word_list = word_list_file.readlines()
    word_list_file.close()
except:
    print()
    print("ERROR: the file with the list of reference words couldn't be found")
    time.sleep(5)
    sys.exit()




def brute_force(string):
    needed_words = len(string)/20


    
    key = 0
    output = ""
    for i in range(26):
        key += 1
        poss = 0
        try:
            repeat = True
            word_addr = 0
            
            while repeat == True:
                if word_list[word_addr].upper()[0:-1] in shift_str(string, key):
                    poss += 1
                    
                word_addr += 1
        except:
            if poss >= needed_words:
                output += shift_str(string, key)
                output += "\n"
    return output



print()
print()
print()



Repeat = True
while Repeat == True:
    for i in range(5):
        print()

    print("Pick one of the following options")
    print("1. Encrypt something")
    print("2. Decrypt something with key")
    print("3. Brute-force decryption")
    In = input("Enter the corresponding number: ")

    if In == "1":
        print()
        print("Encrypt something")
        string = input("Enter the text you want to encrypt: ")
        error = True
        while error == True:
            try:
                key = int(input("Enter the Cypher Key: "))
                error = False
            except:
                error = True
        print()
        print(shift_str(string, key))
              
    elif In == "2":
        print()
        print("Decrypt something with key")
        string = input("Enter the text you want to decrypt: ")
        error = True
        while error == True:
            try:
                key = int(input("Enter the Cypher Key: "))
                error = False
            except:
                error = True
        print()
        print(shift_str(string, -key))

    elif In == "3":
        print()
        print("Brute-force decryption")
        string = input("Enter the text you want to decrypt: ")
        print()
        print("result: ")
        print(brute_force(string))


