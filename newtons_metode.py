#newtons metode

def f(x): 
    return x**5 +3*x -7

def deriver(f, x, dx:float=1e-10): 
    return (f(x+dx)-f(x))/dx

def newton(f, x, iterasjoner:int=100):
    for i in range(iterasjoner):
        if round(x, 10) == round(x-(f(x)/deriver(f,x)), 10):
            break
        x0 = x
        x = x-(f(x)/deriver(f,x))
        if i < 5:
            print(f"{round(x0,5)} - ({round(f(x0),5)}/{round(deriver(f,x0),5)}) = {round(x,5)}")
        
    return x


x0 = float(input("hva er ditt startgjett? "))

print(f"Nullpunkt etter 100 iterasjoner er: xn = {newton(f, x0):.10f}")