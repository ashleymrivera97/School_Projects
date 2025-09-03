def simulate_infection(population, initial_infected, r_number):
    num_infected = initial_infected
    num_deceased = 0
    day = 1
    while population > 0:
        if day == 1:
            print(f'{day} {population}')
            population = population - initial_infected
            day += 1

        else:
            population = population - num_deceased
            print(f'{day} {population}')
            
            num_infected = round(num_infected * r_number)
            print(f'infected is set to {num_infected}')    
                    
            num_deceased = num_deceased + num_infected
            print(f'deceased is set to {num_deceased}')



                        

            day += 1

simulate_infection(1000000, 1000, 1.1)