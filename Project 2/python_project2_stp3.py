import math
from python_project2_stp1 import pretty_print_dollars, pretty_print_int, make_field
from python_project2_stp2 import simulate_infection

def make_line(n):
    return '+' + '-'*n + '+'

def compound_interest(init_principal, acc_rate, acc_cmp_freq, years):
    # when acc_cmp_freq = 0, interest is compounded continuously
    if acc_cmp_freq == 0:
        amount = init_principal * math.exp(acc_rate * years)
    # when acc_cmp_freq != 0, the interest is compounded as shown by the first formula
    else:
        amount = init_principal * math.pow((1 + (acc_rate / acc_cmp_freq)),(acc_cmp_freq * years))

    return amount
    
def simulate_account_balance_mod(init_principal, acc_rate, acc_cmp_freq, setup_fee, years):
    init_principal = init_principal - setup_fee
    max = 0
    for y in range(2, years + 1, 2):
        balance = compound_interest(init_principal, acc_rate, acc_cmp_freq, y)
        # print(f'{y} {round(balance,2)}')
        if balance > max:
            max = balance
    return round(max,2)
        

def simulate_account_balance_pp(init_principal, acc_rate, acc_cmp_freq, setup_fee, years):

    init_principal = init_principal - setup_fee

    highest_balance = simulate_account_balance_mod(init_principal, acc_rate, acc_cmp_freq, setup_fee, years)
    highest_balance_str = pretty_print_dollars(highest_balance)

    len_money_string = len(highest_balance_str)

    # this centers your string in the column
    space = len_money_string + 2

    # print the first line
    print(make_line(6) + make_line(space))

    # print the column headers
    print(make_field('Year', 6) + make_field('Balance', space))

    # print the second line
    print(make_line(6)+ make_line(space))

    # we are printing both column data here
    for y in range(2, years + 1, 2):
        balance = compound_interest(init_principal, acc_rate, acc_cmp_freq, y)
        balance_column = make_field(pretty_print_dollars(round(balance,2)),space)
        year_column = make_field(y,6)
        print(f'{year_column}{balance_column}')

    print(make_line(6)+ make_line(space))

#simulate_account_balance_pp(319335.8063945803, 0.5617958410986084, 0, 4, 19)

def simulate_infection_pp(population, initial_infected, r_number):

    longest_string = pretty_print_int(population) 
    
    if len(longest_string) < len('Population'):
        pop_column_space = len('Population') + 2
    else:
        pop_column_space = len(longest_string) + 2

    # if we knew how many days it would take prior to performing simulate_infection, we could implement the
    # same logic of pop_column_space to day_column_space

    # print the first line
    print(make_line(5) + make_line(pop_column_space))

    # print the column headers
    print(make_field('Day', 5) + make_field('Population', pop_column_space))

    # print the second line
    print(make_line(5)+ make_line(pop_column_space))

    # simulate_infection re-written below
    infected = initial_infected
    deceased = 0
    day = 1

    day_column = make_field(day, 5)
    population_column = make_field(pretty_print_int(population), pop_column_space)

    print(f'{day_column}{population_column}')

    while population > 0:

        deceased = infected
        
        infected = math.ceil(infected * r_number)
        
        day += 1
        
        population = population - deceased

        if population < 0:
            population = 0

        day_column = make_field(day, 5)
        population_column = make_field(pretty_print_int(population), pop_column_space)

        print(f'{day_column}{population_column}')
    
    # print bottom dashed line
    print(make_line(5)+ make_line(pop_column_space))

simulate_infection_pp(10000000, 1000, 1.1)
