/**
 * Extensions required: motor:bit, Sonar
 * 
 * Week 3: Three ultrasonic sensors
 * 
 * Sensor wiring:
 * 
 * Center: P13 trig, P14 echo
 * 
 * Left:   P9  trig, P10 echo
 * 
 * Right:  P15 trig, P16 echo
 * 
 * IMPORTANT: P9 and P10 are shared with the LED matrix.
 * 
 * We must disable the LEDs so they don't interfere
 * 
 * with the left sensor signals.
 */
function readAllSensors () {
    distCenter = sonar.ping(
    DigitalPin.P13,
    DigitalPin.P14,
    PingUnit.Centimeters
    )
    if (distCenter == 0) {
        distCenter = 200
    }
    basic.pause(20)
    distLeft = sonar.ping(
    DigitalPin.P9,
    DigitalPin.P10,
    PingUnit.Centimeters
    )
    if (distLeft == 0) {
        distLeft = 200
    }
    basic.pause(20)
    distRight = sonar.ping(
    DigitalPin.P15,
    DigitalPin.P16,
    PingUnit.Centimeters
    )
    if (distRight == 0) {
        distRight = 200
    }
}
let distRight = 0
let distLeft = 0
let distCenter = 0
led.enable(false)
let FAST = 60
let SLOW = 35
let TURN_SPEED = 50
motorbit.freestyle(FAST, FAST)
basic.forever(function () {
    readAllSensors()
    if (distCenter < 8 && distCenter != 200) {
        motorbit.freestyle(0, 0)
        basic.pause(200)
        motorbit.freestyle(0 - TURN_SPEED, 0 - TURN_SPEED)
        basic.pause(500)
        motorbit.freestyle(0, 0)
        basic.pause(100)
        if (distRight > distLeft) {
            motorbit.freestyle(TURN_SPEED, 0 - TURN_SPEED)
        } else {
            motorbit.freestyle(0 - TURN_SPEED, TURN_SPEED)
        }
        basic.pause(600)
        motorbit.freestyle(0, 0)
        basic.pause(100)
    } else if (distCenter < 18) {
        motorbit.freestyle(0, 0)
        basic.pause(100)
        if (distRight > distLeft) {
            motorbit.freestyle(TURN_SPEED, 0 - TURN_SPEED)
        } else {
            motorbit.freestyle(0 - TURN_SPEED, TURN_SPEED)
        }
        basic.pause(600)
        motorbit.freestyle(0, 0)
        basic.pause(100)
    } else if (distLeft < 10) {
        motorbit.freestyle(FAST, SLOW)
    } else if (distRight < 10) {
        motorbit.freestyle(SLOW, FAST)
    } else if (distCenter < 25) {
        motorbit.freestyle(SLOW, SLOW)
    } else {
        motorbit.freestyle(FAST, FAST)
    }
    basic.pause(50)
})
