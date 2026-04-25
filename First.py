'This is a string in Python' # string in single quotes
"This is a string in Python" # string in double quotes
'''This is a string in Python''' # string in triple quotes
"""This is a string in Python""" # string in triple double-quotes


basicsting = 'string1'
basicstring1="string"
multiplestring='''multiple sring.Template Literal'''
Multiplestring="""Multiple String. Template Literal"""

speechstrin='Tatek Says,"What is that"'

#python indexing operator(same as lists) -[start:ending]

greet = 'Hello World'

#print(greet[0])  #indexing a single char
#print(greet[0:5]) #print a sliced substring from index 0 - 5
#print(greet[3:]) #print everything from 3 index to end
#print(greet*3) #repeat string with * multiplication operator
#print(greet + "smell ya leter") # concatenate with + operator
 
#print(greet.replace('l','@')) replace one string with other
#print(greet.upper())
#print(greet.split('l')) #remove delimiter when run
#print(len(greet)) #len fuction
 
#print(type(str(13))) # now a string
#print(type(13)) # integer
       
#print(type(str(13.13)))
#print(type(13.13))

# lists
animals = ['emu','squirrel','cat']

#print(animals[2])    #cat
#print(animals[1])     #emu
#print(animals[3])   
 
#country = [france','usa', 'italy', 'germany']
#print(country[2])
bool=[True, False,True,False]
mixed=[1,'book', true, [1,2,5]]
#nums = [1,2,3,4,5,6,7,8,9,"10"]  # mixed data types

print(nums[1:8:2])    #2,4,6,8

[start:stop:step]

[2:3:1] #from second to thirs with 1 interval
[2::3] #from 2nd to end with 3 gap
[:5] #from the beginning to 5

#rays start counting from zero

#2d lists

nums =[
     [1, 2, 3],
     [4, 5, 6],
     [7, 8, 9]   
]
#accessing 2d lists
#print(num2[1][2])      #6
print(num2[0][2])      #3


#modify elementsfrom array using [] notation

print(animals)
animals[0] = "Dog"

print(animals)

# add single element

animals.append('deer')
print(animals)

# 

animals2=['bobcat','chipmunk','ferret']

#add multiple element, iterable
animals.extend(['bobcat','chipmunk','ferret'])

print(animals)