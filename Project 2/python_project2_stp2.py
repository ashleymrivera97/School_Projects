import math

def simulate_infection(population, initial_infected, r_number):
    # Initialize variables for below logic
    num_infected = initial_infected
    num_deceased = 0
    day = 0

    '''print(f'{day} {population}')
    print(f'deceased is set to {num_deceased}')
    print(f'infected is set to {num_infected}')
    print ('------------------------')'''

    while population > 0:
        day += 1
        # ...
        #if day == 1:
            # ...
        #    print(f'{day} {population}')
        #    population = population - initial_infected
        #    day += 1        print(f'The math for the next day: {num_deceased} + {num_infected} = {num_infected+num_deceased}')
        print(f'{day} {population}')
        population = population - num_deceased
        num_deceased = num_deceased + num_infected
        num_infected = math.ceil(num_infected * r_number)
        #print(f'Math for the new population: {population} - {num_deceased} = {population-num_deceased}')
        

        #else:
        
        #print(f'deceased is set to {num_deceased}')
        #print(f'infected is set to {num_infected}')
        #print ('------------------------')

        
        #population = population - num_deceased

        
        

#simulate_infection(1000000, 1000, 1.1)

# Step 2 of Tabular Reports

# An infected animal dies the next day
# Before it dies, it infects a certain number of other animals

def simulate_infection(population, initial_infected, r_number):
    # first row will show the full population before any of the animals die
    # last row shows 0

    # assign two variables for infected and deceased

    infected = initial_infected
    deceased = 0
    day = 1

    print(f'{day} {population}')

    while population > 0:

        deceased = infected
        
        infected = math.ceil(infected * r_number)
        
        day += 1
        
        population = population - deceased

        if population < 0:
            population = 0

        print(f'{day} {population}') 

       


simulate_infection(1000000, 1000, 1.1)