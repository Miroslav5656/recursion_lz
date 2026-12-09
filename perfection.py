def sumi(n,di=1): #функция которая считает сумму всех делителей кроме самого себя
    if di>n//2:
        return 0
    elif n%di==0:
        return di+sumi(n,di+1)
    return sumi(n,di+1)
def perf(n): #дает ответ совершенное ли число
    if n<=1:
        return False
    return sumi(n)==n
num=int(input("Введите число: "))
if perf(num): #если число совершенное то выводит совершенное если нет то нет
    print(f"Число {num} совершенное.")
else: 
    print(f"Число {num} не совершенное.")