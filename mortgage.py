# midterm.py

def calculate_mortgage():
    # 1. Inputs
    try:
        p_input = float(input("enter Principal: "))
        annual_rate = float(input("enter annual rate: "))
        closing_cost = input("enter closing cost (optional): ")
        closing_cost = float(closing_cost) if closing_cost else 0.0
        
        years_input = input("mortgage years separated by spaces: ")
        # Convert the space-separated string into a list of integers
        years_list = [int(y) for y in years_input.split()]
    except ValueError:
        print("Invalid input. Please ensure you enter numbers for principal, rate, and years.")
        return

    # Adjust principal by adding closing costs for the calculation
    p_total = p_input + closing_cost
    
    # Table Header
    print(f"{'Principal':<15} {'Interest':<15} {'Term (yrs)':<15} {'Payment':<25} {'Cost':<15}")

    for yrs in years_list:
        # We need to calculate both Monthly (12) and Bimonthly (24)
        for freq_name, freq_val in [("Monthly", 12), ("Bimonthly", 24)]:
            
            # r = annual rate / (12 or 24) / 100 (to get decimal)
            r = (annual_rate / 100) / freq_val
            
            # n = total number of payments
            n = yrs * freq_val
            
            # Formula: M = P * (r * (1 + r)**n) / ((1 + r)**n - 1)
            numerator = r * (1 + r)**n
            denominator = ((1 + r)**n) - 1
            
            payment = p_total * (numerator / denominator)
            
            # Total Cost = (sum of payments - principa)
            total_cost = (payment * n) - p_total
            
            # Formatting the output row
            p_str = f"${p_total:,.2f}"
            rate_str = f"{annual_rate}%"
            pay_str = f"${payment:,.2f} {freq_name}"
            cost_str = f"${total_cost:,.2f}"
            
            print(f"{p_str:<15} {rate_str:<15} {yrs:<15} {pay_str:<25} {cost_str:<15}")

            



if __name__ == "__main__":
    calculate_mortgage()
    # Input function so the program doesn't close on its own
    input("press enter to exit")