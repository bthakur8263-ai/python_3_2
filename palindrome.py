# checking if a given string is a palindrome


value = 'a,b,c,d,e,f,e,d,c,b,a'

value2 = value.replace(',','')

reverce = value2[::-1]

print(value)
print(value2)
print(value2==reverce)
print('_' * 20)

