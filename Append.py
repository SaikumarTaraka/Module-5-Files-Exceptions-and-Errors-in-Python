file1 = open('sample.txt','a')
value = str(input("Enter a text: "))
file1.write(value+"\n")
file1.close()

file1 = open('sample.txt','r')
file = file1.read()
print(file)
file1.close()
