#猜大小
player = 1000
import random
while player > 0:
    g =input("来猜大小吧！（猜大就输b,猜小就输s):")
    v = random.randint(0,11)

    if v > 5:
        if g == "b":
            print("牛逼猜对了,给你1000元")
            player += 1000
            print("你现在还有：",player)
        else:
            print("猜错了，扣除800元")
            player -= 800
            print("你现在还有：",player)
    elif v == 5:
        print("不大也不小，白送你10元")
        player += 10
        print("你现在还有：",player)
    elif v < 5:
        if g == "s":
            print("牛逼猜对了,给你1000元")
            player += 1000
            print("你现在还有：",player)
        else:
            print("猜错了，扣除999元")
            player -= 999
            print("你现在还有：",player)
    continue
while player <= 0:
    print("你破产了，游戏结束")
    r = input("想退出？抄一遍：“一人参赌全家遭殃，众人参赌，难奔小康！”")
    if r == "一人参赌全家遭殃，众人参赌，难奔小康！":
        break
    else:
        print("抄错了，再抄一遍")



    



