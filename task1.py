 # Write a program for computing GCD of 2 numbers with optimal data structures and less time-consuming.
 #    The program should take input from console or args and should handle unexpected inputs    
 #    Constraints:
 #        - For loop is not allowed
 #        - input should be in words:
 #            - e.g.: onetwo = 12, sixone = 61
 #        - words will be within zero to nine
 #        - Cannot use inbuilt methods like max, min, or any math function    
 #    Example 1:
 #        - Input 1: onezero
 #        - Input 2: twozero
 #        - Output: onezero
 #    Example 2:
 #        - Input 1: twosix
 #        - Input 2: twofour
 #        - Output: two

mapp = {
        'zero': 0,
        'one': 1,
        'two': 2,
        'three': 3,
        'four': 4,
        'five': 5,
        'six': 6,
        'seven': 7,
        'eight': 8,
        'nine': 9,
    }

def get_num_value(num):
    global mapp

    curr = ''
    n = ''
    for c in num:
        curr += c
        if curr in mapp:
            n += str(mapp[curr])
            curr = ''

    if len(curr) > 0:
        return None
    return int(n)


def get_gcd(n1, n2):
    
    gcd = 1
    if n1 > n2:
        n1, n2 = n2, n1
    for i in range(2, n1 + 1):
        if (n1 % i == 0 and n2 % i == 0):
            gcd = i

    return gcd



def calculate_gcd(num1:str, num2:str):
    
    try:
        number1 = get_num_value(num1)
        number2 = get_num_value(num2)

        if number1 == None or number2 == None:
            raise Exception("Not a valid input")
            
        gcd = str(get_gcd(number1, number2))

        global mapp
        res = ''
        for i in gcd:
            # print(res)
            for key, value in mapp.items():
                if value == int(i):
                    res += key

        return res
    except Exception as e:
        print(f"ERROE occured while calculating gcd: {e}")


first_number = input("Enter a number as a string (like onetwo for 12): ")
second_number = input("Enter second number as a string (like onetwo for 12): ")

result = calculate_gcd(first_number, second_number)
print(f"The gcd is: {result}")