from tkinter import *
from tkinter import ttk
import os  

click = 1
score = 50
price_product1 = 50

print ("поместите это окно в левый верхний или любой удобный вам угол и сделайте его меньше\n чтобы закрыть все окна и закончить игру, закройте это окно")

# выод кликов
def print_score():
    global score
    global click
    score += click
    os.system('cls')  
    print('клики: ',score)

def credits():
    window_with_credits = Toplevel()
    window_with_credits.title("Инфо")
    window_with_credits.geometry("250x500+1295+0")
    window_with_credits.resizable(False, False)
    
    label_credits = Label(window_with_credits,text="создатель - гоша")
    label_credits()



# функция для кнопки в менью "магазин"
def shop():
    window_with_shop = Toplevel()
    window_with_shop.title("💲магазин💲")
    window_with_shop.geometry("250x500+1295+0")
    window_with_shop.resizable(False, False)
    
    product_btn = Button(window_with_shop,text=f"+1 сила клика \nцена {price_product1} кликов",command=lambda: [product1(), window_with_shop.destroy()])
    product_btn.pack()


# функция для первого продукта


def product1():     
    global score
    global click
    global price_product1

    if score >= price_product1:
        score -= price_product1
        price_product1 += int(price_product1*0.5)
        click += 1
# окно для меню
window_with_menu = Tk()
window_with_menu.title("🎮меню🎮")
window_with_menu.geometry("225x150+1495+0")
window_with_menu.resizable(False, False)

# кнопки для меню
shop_btn = Button(window_with_menu,text="💲магазин💲", command = shop)
shop_btn.pack(fill = X)
credit_btn = Button(window_with_menu,text="Инфо", command = credits)
credit_btn.pack(fill = X)


# окно "клик"
window_with_button = Tk()
window_with_button.title("👆👆👆")
window_with_button.geometry("250x150+1720+0")
window_with_button.resizable(False, False)

# кнопка для окна "клик"
click_btn = Button(window_with_button,text="\n\n\n\n👆клик👆\n\n\n\n\n", command = print_score)
click_btn.pack(fill=X)

window_with_button.mainloop()
window_with_menu.mainloop()
