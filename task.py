print("Welcome to the Band Name Generator.")
city_name = str(input("Enter name of the city you were born:\n"))
pet_name = str(input("Enter name of your first pet:\n"))
pet_name = pet_name.lower()
city_name1 = city_name[:3]
pet_name1 = pet_name[:-2]

band_name = city_name1 + pet_name1
print("Your Band Name is " + f"\"{band_name}\"")