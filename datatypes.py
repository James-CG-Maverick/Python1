age = 56 #integer
temperature = 34.4 #Float
greeting = "Hey,Hey!" #string
isMarried = True #Boolean

print("i am", age, "years old")
print("The body temperature of the patient is", temperature, "today!")
print(greeting, "Glory")
print("Are you married?:", isMarried)

#Data structures- it's used to store multiple variables in a single variable.

cars = ["Toyota" , "Audi" , "Volvo" , "BMW"] #List
print(cars) #List - ordered and changeable

fruits = ["apple", "banana", "cherry"]  #Tuple - ordered and unchangeable
print(fruits)

countries = {"Italy" , "Romania" , "Greece" , "France" , "Georgia"} #Set - unordered
print(countries)

student = {
    "firstname" : "John",
    "lastname" : "Doe",
    "age" : "19",
    "course" : "FullStack",
    "gender" : "Male",
}
print(student)

print(student["firstname"])

print(int(temperature))

