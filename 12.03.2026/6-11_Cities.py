### Try it yourself ### Python Crash course ###
# Date: 12.03.2026

# 6-11. Cities: Make a dictionary called cities. Use the names of three cities
# as keys in your dictionary. Create a dictionary of information about each city
# and include the country that the city is in, its approximate population, and
# one fact about that city. The keys for each city’s dictionary should be
#something like country, population, and fact. Print the name of each city and
# all of the information you have stored about it.



cities = {
    'mexico' : {'country' : 'mexico', 'polulation' : '9.2 M' , 'fact' : 'Independence in 1810'},
    'medeillin' : {'country' : 'colombia', 'polulation' : '2.5 M' , 'fact' : 'It is founded 350 years ago'},
    'sao paulo' : {'country' : 'brazil', 'polulation' : '214.2 M' , 'fact' : 'Independence in 1822'}
    }

for citi, itms in cities.items():
    print(f"\n{citi.title()}")
    for k,v in itms.items():
        print(f"{k.title()}: {v.title()}")

        