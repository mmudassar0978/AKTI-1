# def div(a,b):
#     return a/b

# try:
#     ans = div(8,4)
#     print(ans)
# except Exception as e:
#     print(e)



# items = [1,2,3,4,5]

# try:
#     item = items[2]
#     print(item)
# except Exception as e:
#     print("Error : Item not present in the list.")
#     print(e)


'''
#File Handling
Main two functions : Open -> read, write and 
and close

close: 

with open('testing.txt', 'r')
open(<file_name>, 'mode')

Modes:
"r" → Read (default, file must exist)

"w" → Write (creates new file or overwrites existing)

"a" → Append (adds data at the end of file)

"x" → Create (error if file already exists)

"b" → Binary mode (for images, videos, etc.)

"t" → Text mode (default)
'''


'''
list = [50, 100, 200, 300]
sum = sum(list)


file = open('test.txt', mode = 'w')

text = """
The Importance of Reading Books in the Digital Age
Despite the pervasive influence of digital media, the act of reading physical books remains a vital practice for personal and intellectual development. In an era of fast-paced digital content, books cultivate deep thinking and sustained concentration, skills that are often diminished by the constant stream of notifications. They offer a unique pathway to knowledge and imagination, fostering empathy and sharpening critical thinking skills through in-depth narratives and complex ideas. Furthermore, engaging with print helps to reduce screen time, which can protect eyesight and improve sleep patterns. As a timeless source of learning and a sanctuary from digital distractions, books are indispensable tools for personal growth and a more thoughtful existence."""

file.write(str(sum))
file.close()



with open('test.txt', mode = 'r') as file:
    for line in file:
        print(line.strip())

'''


p = "This is paragraph and \n new line"
p.replace("\n", "")
print(p)

p = "This is paragraph and \n new line"
print(p)

#Assignment, each class top, lowest and avg marks print. In each class how much student pass and fail. Then overall how much fail and pass in school. Top, lowest and avg from overall school. Acces data from file and make report name fie to store data.







