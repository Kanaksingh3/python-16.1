with open('codingal.txt', 'w') as file:
    file.write("Hi I am Kanak!")
file.close()
with open('codingal.txt', 'r') as file:
    data = file.readlines()
    print("Word in these files are...")
    for line in data:
        word = line.split()
        print (word)
file.close()