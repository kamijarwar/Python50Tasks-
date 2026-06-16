print("=== PYTHON 50 TASKS PROJECT ===")


# ================= TASK FUNCTIONS =================

def task1(): print("Hello User!")

def task2():
    age = int(input("Enter age: "))
    print("After 10 years:", age + 10)

def task3():
    a = int(input())
    b = int(input())
    print("Sum:", a + b)

def task4():
    l = int(input("Length: "))
    w = int(input("Width: "))
    print("Area:", l * w)

def task5():
    c = float(input("Celsius: "))
    print("Fahrenheit:", (c * 9/5) + 32)

def task6():
    n = int(input())
    print("Even" if n % 2 == 0 else "Odd")

def task7():
    a, b = map(int, input().split())
    print(max(a, b))

def task8():
    a, b, c = map(int, input().split())
    print(max(a, b, c))

def task9():
    n = int(input())
    f = 1
    for i in range(1, n+1):
        f *= i
    print(f)

def task10():
    n = int(input())
    for i in range(1, 11):
        print(n, "x", i, "=", n*i)

def task11():
    n = input()
    print(n[::-1])

def task12():
    n = input()
    print("Palindrome" if n == n[::-1] else "Not Palindrome")

def task13():
    n = input()
    print(len(n))

def task14():
    n = input()
    print(sum(int(i) for i in n))

def task15():
    lst = list(map(int, input().split()))
    print(sum(lst))

def task16():
    lst = list(map(int, input().split()))
    print(max(lst))

def task17():
    lst = list(map(int, input().split()))
    print(min(lst))

def task18():
    for i in range(1, 11):
        print(i)

def task19():
    i = 1
    while i <= 10:
        print(i)
        i += 1

def task20():
    for i in range(1, 21):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

def task21():
    n = int(input())
    flag = True
    for i in range(2, n):
        if n % i == 0:
            flag = False
    print("Prime" if flag else "Not Prime")

def task22():
    n = int(input())
    for i in range(1, 11):
        print(i * n)

def task23():
    a = int(input())
    b = int(input())
    op = input("+ - * / : ")

    if op == "+":
        print(a+b)
    elif op == "-":
        print(a-b)
    elif op == "*":
        print(a*b)
    elif op == "/" and b != 0:
        print(a/b)
    else:
        print("Invalid")

def task24():
    s = input()
    print(len(s))

def task25():
    print(input().upper())

def task26():
    print(input().lower())

def task27():
    s = input().lower()
    c = 0
    for ch in s:
        if ch in "aeiou":
            c += 1
    print(c)

def task28():
    s = input()
    print(len(s.split()))

def task29():
    a = input()
    b = input()
    a, b = b, a
    print(a, b)

def task30():
    n = int(input())
    print(n*n)

def task31():
    n = int(input())
    print(n*n*n)

def task32():
    a = int(input())
    b = int(input())
    print(a**b)

def task33():
    lst = list(map(int, input().split()))
    print(sum(lst)/len(lst))

def task34():
    lst = list(map(int, input().split()))
    x = int(input())
    print("Found" if x in lst else "Not Found")

def task35():
    s = input()
    print(s.replace("a", "@"))

def task36():
    s = input()
    print(s.replace(" ", ""))

def task37():
    lst = []
    lst.append(input())
    print(lst)

def task38():
    lst = list(map(int, input().split()))
    lst.sort()
    print(lst)

def task39():
    lst = list(map(int, input().split()))
    lst.reverse()
    print(lst)

def task40():
    d = {"name": "Kami", "age": 20}
    print(d)

def task41():
    d = {"name": "Kami", "age": 20}
    print(d.get("name"))

def task42():
    lst = list(set(map(int, input().split())))
    print(lst)

def task43():
    t = (1, 2, 3)
    a, b, c = t
    print(a, b, c)

def task44():
    for i in range(1, 6):
        print("*" * i)

def task45():
    for i in range(1, 6):
        print(" " * (5-i) + "*" * i)

def task46():
    for i in range(10, 0, -1):
        print(i)

def task47():
    n = int(input())
    print(sum(range(1, n+1)))

def task48():
    n = int(input())
    s = 0
    for i in range(1, n+1):
        s += i * n
    print(s)

def task49():
    u = input("user: ")
    p = input("pass: ")
    print("Login Success" if u == "admin" and p == "1234" else "Fail")

def task50():
    print("All Tasks Completed 🚀")


# ================= MENU =================

tasks = {
    1: task1, 2: task2, 3: task3, 4: task4, 5: task5,
    6: task6, 7: task7, 8: task8, 9: task9, 10: task10,
    11: task11, 12: task12, 13: task13, 14: task14, 15: task15,
    16: task16, 17: task17, 18: task18, 19: task19, 20: task20,
    21: task21, 22: task22, 23: task23, 24: task24, 25: task25,
    26: task26, 27: task27, 28: task28, 29: task29, 30: task30,
    31: task31, 32: task32, 33: task33, 34: task34, 35: task35,
    36: task36, 37: task37, 38: task38, 39: task39, 40: task40,
    41: task41, 42: task42, 43: task43, 44: task44, 45: task45,
    46: task46, 47: task47, 48: task48, 49: task49, 50: task50
}


# ================= RUN LOOP =================

while True:
    print("\n1-50 Task | 0 Exit")
    choice = int(input("Enter choice: "))

    if choice == 0:
        print("Goodbye 👋")
        break

    if choice in tasks:
        tasks[choice]()
    else:
        print("Invalid choice")