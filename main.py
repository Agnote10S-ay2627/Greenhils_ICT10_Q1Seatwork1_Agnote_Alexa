#Declaring Variables
from pyscript import display, document


fullname = 'Alexa Desiree C. Agnote' #String
currentage = 15 #Integer
height4 = 157.48 #Float
countries_to_visit = ['Japan', 'Italy', 'China'] #List
student_type = False #Boolean
my_dictionary = {'color':'blue', 'car_brand':'Ferrari', 'shoe_size':6,'bestfriend':'Miishka'} #Dictionary
favorite_fruits = {'strawberry', 'pineapple', 'grapes', 'watermelon', 'mango'} #Set
days_of_week = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday') #Tuple

#Displaying Variable Data Types
display(type(fullname), target='result')
display(type(currentage), target='result')
display(type(height4), target='result')
display(type(countries_to_visit), target='result')
display(type(student_type), target='result')
display(type(my_dictionary), target='result')
display(type(favorite_fruits), target='result')
display(type(days_of_week), target='result')

#Displaying Variable Data
document.getElementById('result').innerHTML = f'Good day! My full name is <i>{fullname}</i>. I was born on July 11, 2011, making me {currentage} years old and I am currently {height4}cm tall. My student type is {student_type} as I have been attending OBMC ever since Casa. <br> <br> On a side note, <br> Some countries I would like to visit are Japan, Italy, and China. <br> A few facts about me/things I enjoy are {my_dictionary} <br> My favorite fruits are {favorite_fruits}. <br> The days of the week are {days_of_week}.'
