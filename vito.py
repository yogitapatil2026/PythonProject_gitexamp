print('hello world')
print('program of prime number')
a=int(input('enter a number'))
for i in range(2,a):
    if a%i==0:
        print(a,"is no prime")
        break
else:
        print(a,"is  prime")