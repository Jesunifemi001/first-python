#print("hello world")
#mynum=20
#print(type(mynum))
#print(2**2)
#rice = True
#Beans = False

#if rice and Beans:
    #print("good for me")
#else: 
#    print("it is well")


#code = input('enter ussd code: ')
#if code == '*312#':
#    print('''
#        1. data plan
#        2. buy airtime
#        3. check balance
        #. exit
#    ''')
#else:
  #  print('invalid ussd code')

   # number = input('input even number: ')
   # if number == '2':
    #    print('Correct')
    #else: 
#        print('incorrect')

#Val = "Hello Tife"
#print(Val[0:3])
#print(Val[6:])
#print(Val.upper())
#print(Val.lower())
#print(Val.capitalize())

#user = input('press yes to continue and no to quit: ').lower() .strip() 
#if user == 'yes':
#    print('continue')
#else:
#    print('Bye bye')

#val = " Hello Tife "
#print(len(val.strip()))
#print(len(val.lstrip()))
#print(len(val.rstrip()))

#val = "Hello Tife"
#print(val.split())
#splitted = val.split()
#print("".join(splitted))
#print(" ".join(splitted))

#val = "Hello Tife. You are in python class. Enjoy"
#splitted = (val.split('.'))
#print(splitted)
#print(" + ".join(splitted))

#val = "Hello Tife"
#print(val.startswith('H'))
#print(val.endswith('e'))

#email = input('Email: ').strip() .lower()
#if email.find('@') == -1 or email.find('.') == -1:
#    print('invalid email')

#print('it\'s mine')
#print('it\'s mine\nwhat about yours?')
#print('it\'s mine\bwhat about yours?')
#print('it\'s mine\rwhat about yours?')

#mlist = ('nissan', 'BMW', 'Tesla', 'Audi')
#print(mlist)
#print(mlist[0])
#print(mlist[-1])
#print(mlist[2:])
#print(mlist[0][0])
#print(mlist[1][1])
#print(mlist[0])

#mlist[2] = 'Audin'
#print(mlist)

#mlist.append('ford')
#print(mlist)
mlist = ['nissan', 'BMW', 'Tesla', 'Audi', 'toyota', 'Benz', 'porshe']
#print(mlist)
#mlist.append("ford")
#print(mlist)
#mlist.append("ford")
#print(mlist)
#mlist.pop()
#mlist.pop(5)
#print(mlist.pop(5))
#mlist.remove('toyota')
#mlist.insert(0, 'mazda')
#print(mlist)

#num = [1,2,3]
#for x in num:
#    print(x)

#for i in range(5):
#    print('welcome')
#   print(i)
for x in range(0, 6):
    print('welcome', x)