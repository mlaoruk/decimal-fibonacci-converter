def print_menu():
  print("""What would you like to do?
            1. Convert Decimal to Fibonacci
            2. Convert Fibonacci to Decimal
            3. Exit""")
  
def get_positive_integer():
  while True:
    try:
      number = int(input("Enter a positive integer: "))
      if number <= 0:
        print("Number must be strictly positive. Try again.")
      else:
        return number
    except ValueError:
      print("Invalid input. Try again.")
def get_fibonacci(n):
  if n == 1:
    return 1
  elif n == 2:
    return 1
  else:
    fib_arr = [1,1]
    for i in range(2,n):
      fib_arr.append(fib_arr[i-1] + fib_arr[i-2])
    return fib_arr[n-1]
def convert_to_decimal(num):
  if num == '0':
    return 0
  decimal_num = 0
  for i in range(len(num)):
    decimal_num += int(num[len(num)-i-1]) * get_fibonacci(i+1)
  return decimal_num
def get_option(n):
  while True:
    option = input(f"Enter an option (1-{n}): ")
    try:
      int_option = int(option)
      if 1 <= int_option <= n:
        return int_option
      else:
        print(f"Invalid option '{option}'. Try again.")
    except ValueError:
      print(f"Invalid option '{option}'. Try again.")
while True:
  print_menu()
  option = get_option(3)
  
  if option == 1:
    decimal_num = get_positive_integer()
    fib_num = []
    i = 1
    while decimal_num > 0:
      fib_i = get_fibonacci(i)
      if fib_i <= decimal_num:
        fib_num.insert(0, '1')
        decimal_num -= fib_i
      else:
        fib_num.insert(0, '0')
      i += 1
    fib_num = ''.join(fib_num)
    print(f"Fibonacci representation: {fib_num}")
  
  elif option == 2:
    fib_num = input("Enter a Fibonacci number: ")
    decimal_num = convert_to_decimal(fib_num)
    print(f"Decimal representation: {decimal_num}")
  
  elif option == 3:
    print("Bye!")
    break