import random
import time

pc = 0
me = 0

while True:
    
    score = me - pc
    choise = int(input("Камень, ножницы бумага! Выбирай!\n1. Камень \n2. Ножницы \n3. Бумага \n4. Счет \n5. Выход\n"))
    choise_pc = random.randint(1, 3)
    time.sleep(0.5)

    if choise == 1:
        print("Ага! Ты выбрал камень!")
        if choise_pc == 1:
            print("Выходит, у нас ничья! Ещё раз?")
            continue
        if choise_pc == 2:
            print("Эх! У меня ножницы, я проиграл... Еще раз?")
            me += 1
            continue
        if choise_pc == 3:
            print("У меня бумага! Я выиграл! Еще раз?")
            pc += 1

    if choise == 2:
        print("Ага! Ты выбрал ножницы!")
        if choise_pc == 1:
            print("У меня камень! Я выиграл! Еще раз?")
            pc += 1
            continue
        if choise_pc == 2:
            print("Выходит, у нас ничья! Ещё раз?")
            continue
        if choise_pc == 3:
            print("Эх! У меня бумага, я проиграл... Еще раз?")
            me += 1

    if choise == 3:
        print("Ага! Ты выбрал бумагу!")
        if choise_pc == 1:
            print("Эх! У меня камень, я проиграл... Еще раз?")
            me += 1
            continue
        if choise_pc == 2:
            print("У меня ножницы! Я выиграл! Еще раз?")
            pc += 1
            continue
        if choise_pc == 3:
            print("Выходит, у нас ничья! Ещё раз?")

    if choise == 4:
        if score < 0:
            score = pc - me
            print("Я выигрываю с", score, "очками в свою пользу! У меня", pc, "очков, а у тебя", me)
            continue
        if score == 0:
            print("У нас ничья! У меня", pc, "очков, а у тебя", me)
            continue
        else:
            print("Ты меня выигрываешь на", score,"очков!У меня", pc, "очков, а у тебя", me)
            continue
    if choise == 5:
        print("Ну что-ж... Прощай! Приходи еще!")
        break
