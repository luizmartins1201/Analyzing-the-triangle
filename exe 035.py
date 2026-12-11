print('-=-' * 10)
print('TRIANGLE VALIDATOR')
print('Enter the lengths of the three segments to check if they can form a triangle.')
print('-=-' * 10)

# Colors
GREEN = '\033[4;30;42m'
RED = '\033[4;33;41m'
YELLOW = '\033[93m'
RESET = '\033[0m'

# Get user input for the lengths of the three segments
n1 = float(input('First segment: ')) 
n2 = float(input('Second segment: '))
n3 = float(input('Third segment: '))

# Check if the segments can form a triangles
if n1 < n2 + n3 and n2 < n1 + n3 and n3 < n1 + n2:
    print(f"{GREEN}The numbers CAN form a triangle {RESET}")
else:
    print(f"{RED}The numbers cannot form a triangle {RESET}")

print('-=-' * 10)
print(f'{YELLOW}Thank you for using the triangle validator!{RESET}')
