from math import *
import matplotlib.pyplot as plt


def f(x, func):  
    # تبدیل علامت ^ به ** و مدیریت توابع نمایی e^
    func = func.replace('^', '**')
    func = func.replace('e', 'exp(1)')
    return eval(func)


def plot_function(a, b, func, label="f(x)"):
    x_vals = [x/100 for x in range(int(a*100), int(b*100))] 
    y_vals = [f(x, func) for x in x_vals]  
    
    plt.plot(x_vals, y_vals, label=label)  
    plt.axhline(0, color='black', linewidth=1)  
    plt.title("Bisection Method Visualization")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()


def highlight_section(a, b):
    plt.fill_between([a, b], -10, 10, color='red', alpha=0.2)  
    plt.pause(1)  


def bisection_method(a, b, deghat, func):  
    if f(a, func) * f(b, func) >= 0:  
        print("تابع در این بازه تغییر علامت نمی‌دهد.")  
        return None  

    a_orig, b_orig = a, b  
    
    while True:  
        plt.clf()  # پاک کردن نمودار قبلی
        plot_function(a_orig, b_orig, func)  
        highlight_section(a, b)  

        x = (a + b) / 2  
        fx = f(x, func)
        abs_fx = abs(fx)
        print(f"نقطه میانی: {x}, f(x): {fx}, abs(f(x)): {abs_fx}")
         
        if abs_fx < deghat: 
            print(f"ریشه تقریباً: {x}")  
            plt.show()  
            return x  

        if f(a, func) * fx < 0:  
            b = x  
        else:  
            a = x  


def plot_overview(func):
    plt.figure(figsize=(8, 6))
    plot_function(-10, 10, func, label="Overview of f(x)")
    plt.title("Overview Plot [-10, 10]")
    plt.show()


func = input("تابع را وارد کنید (از 'x' استفاده کنید): ")
a = float(input("مقدار a را وارد کنید: "))  
b = float(input("مقدار b را وارد کنید: "))  
deghat = float(input("مقدار دقت را وارد کنید: "))  

plot_overview(func)

bisection_method(a, b, deghat, func)
