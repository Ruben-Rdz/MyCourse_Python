### Try it yourself ### Python Crash course ###
# Date: 12.03.2026

# 6-12. Extensions: We’re now working with examples that are complex
# enough that they can be extended in any number of ways. Use one of the
# example programs from this chapter, and extend it by adding new keys and
#values, changing the context of the program, or improving the formatting of
# the output.



cities = {
    'mexico' : {'country' : 'mexico', 'polulation' : '9.2 M' , 'fact' : 'Independence in 1810'},
    'medeillin' : {'country' : 'colombia', 'polulation' : '2.5 M' , 'fact' : 'It is founded 350 years ago'},
    'sao paulo' : {'country' : 'brazil', 'polulation' : '214.2 M' , 'fact' : 'Independence in 1822'}
    }

for citi, itms in cities.items():
    print(f"\n{citi.title()}")
    for k,v in itms.items():
        # print(f"{k.title()}: {v.title()}")
        print(f"{v.title()}")

        