def pascal(n):#функция которая вычисляет и выдает треугольник паскаля
    if n==1:
        return [[1]]
    if n==0:
        return []
    else:
        res=pascal(n-1)
        act=[1]
        pred=res[-1]
        for i in range(len(pred)-1): #вычисляет все числа новых строк
            act.append(pred[i]+pred[i+1])
        act+=[1]
        res.append(act)
        return res
ri=int(input("Введите число: "))
for r in pascal(abs(ri)): #выводит каждую строку
    print(r)