#modulus (%) näitab jääki jagamisel

n = int(input("Sisesta täisarv: "))

#if n % 2 == 0:
#    print("Arv on paaris")
#else: print("Arv on paaritu")#

#ternary operator
#print("Arv on paaris" if n % 2 == 0 else "Arv on paaritu")

match n % 2:
    case 0:
         print("Arv on paaris")
    case 1:
         print("Arv on paaritu")