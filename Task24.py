cities = ["Hyderabad", "Chennai", "Delhi"]
city = input("Enter city to remove: ")
if city in cities:
    cities.remove(city)
    print(city, "removed")
else:
    print(city, "not found")
print(cities)