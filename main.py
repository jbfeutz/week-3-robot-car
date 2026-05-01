"""

Extensions required: motor:bit, Sonar

"""
"""

Week 3: Three ultrasonic sensors — left, center, right

"""
"""

Sensor wiring:

"""
"""

Center: P13 trig, P14 echo

"""
"""

Left:   P1  trig, P2  echo

"""
"""

Right:  P15 trig, P16 echo

"""
def readRight():
    global f
    f = sonar.ping(DigitalPin.P15, DigitalPin.P16, PingUnit.CENTIMETERS)
    if f == 0:
        f = 200
    return f
def readAllSensors():
    global distCenter, distLeft, distRight
    distCenter = readCenter()
    basic.pause(20)
    distLeft = readLeft()
    basic.pause(20)
    distRight = readRight()
def readCenter():
    global d
    d = sonar.ping(DigitalPin.P13, DigitalPin.P14, PingUnit.CENTIMETERS)
    if d == 0:
        d = 200
    return d
def readLeft():
    global e
    e = sonar.ping(DigitalPin.P1, DigitalPin.P2, PingUnit.CENTIMETERS)
    if e == 0:
        e = 200
    return e
e = 0
d = 0
distRight = 0
distLeft = 0
distCenter = 0
f = 0
FAST = 60
SLOW = 35
TURN_SPEED = 50
motorbit.freestyle(FAST, FAST)

def on_forever():
    readAllSensors()
    if distCenter < 8 and distCenter != 200:
        # EMERGENCY: reverse then turn toward open side
        motorbit.freestyle(0, 0)
        basic.pause(200)
        motorbit.freestyle(0 - TURN_SPEED, 0 - TURN_SPEED)
        basic.pause(500)
        motorbit.freestyle(0, 0)
        basic.pause(100)
        if distRight > distLeft:
            motorbit.freestyle(TURN_SPEED, 0 - TURN_SPEED)
        else:
            motorbit.freestyle(0 - TURN_SPEED, TURN_SPEED)
        basic.pause(450)
        motorbit.freestyle(0, 0)
        basic.pause(100)
    elif distCenter < 18:
        # WALL AHEAD: turn toward the more open side
        motorbit.freestyle(0, 0)
        basic.pause(100)
        if distRight > distLeft:
            motorbit.freestyle(TURN_SPEED, 0 - TURN_SPEED)
        else:
            motorbit.freestyle(0 - TURN_SPEED, TURN_SPEED)
        basic.pause(400)
        motorbit.freestyle(0, 0)
        basic.pause(100)
    elif distLeft < 10:
        # LEFT WALL CLOSE: arc right
        motorbit.freestyle(FAST, SLOW)
    elif distRight < 10:
        # RIGHT WALL CLOSE: arc left
        motorbit.freestyle(SLOW, FAST)
    elif distCenter < 25:
        # APPROACHING: creep
        motorbit.freestyle(SLOW, SLOW)
    else:
        # ALL CLEAR: cruise
        motorbit.freestyle(FAST, FAST)
    basic.pause(50)
basic.forever(on_forever)
