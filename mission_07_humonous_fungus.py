from pybricks.hubs import PrimeHub
from pybricks.parameters import Color, Direction, Port, Stop
from pybricks.pupdevices import ColorSensor, Motor
from pybricks.robotics import DriveBase
from pybricks.tools import wait

# Set up.
prime_hub = PrimeHub()
left_wheel = Motor(Port.A, Direction.COUNTERCLOCKWISE)
right_wheel = Motor(Port.E, Direction.CLOCKWISE)
front_motor = Motor(Port.D, Direction.CLOCKWISE)
rear_motor = Motor(Port.C, Direction.CLOCKWISE)
left_color_sensor = ColorSensor(Port.B)
right_color_sensor = ColorSensor(Port.F)
WHEEL_DIAMETER = 85.5
WHEEL_TRACK = 141.7
PIVOT_RADIUS = WHEEL_TRACK / 2
LEFT_PIVOT = WHEEL_TRACK / -2
RIGHT_PIVOT = WHEEL_TRACK / 2
BASIC_GEAR_RATIO = (36 / 28) * (20 / 12)
CUSTOM_GEAR_RATIO = (36 / 28) * (28 / 12)
drive_base = DriveBase(left_wheel, right_wheel, WHEEL_DIAMETER, WHEEL_TRACK)
hub_name = prime_hub.system.name()

def wait_for_gyro(timeout_ms, min_red_ms):
    # This subroutine waits for the gyro to be ready before returing to the calling program
    timer = 0
    prime_hub.light.on(Color.RED)
    while not prime_hub.imu.ready() or timer < min_red_ms:
        wait(10)
        timer = timer + 10
        if timer > timeout_ms:
            print('WARNING: gyro not ready - is the robot sitting still?')
            raise SystemExit
    prime_hub.imu.reset_heading(0)
    drive_base.use_gyro(True)
    prime_hub.light.on(Color.GREEN)
    print('Gyro operational')


# The main program starts here.
# Do not change  code above this line.  It is the generic setup code for all Nytro team programs
# Mission  10: Biocentric Architecture
wait_for_gyro(1000, 500)
print('This is a Nytro Robot')
front_motor.reset_angle(0)
print('Connected to: ', hub_name)
print('Gear Ratio', CUSTOM_GEAR_RATIO)
# move forward to clear jig
drive_base.straight(200)
# move to the mission coordinates, and turn north
drive_base.move_by(dx=403, dy=265)
drive_base.turn(0, absolute=True)
# move hook under mission and lift  up
drive_base.straight(40)
front_motor.run_target(500, BASIC_GEAR_RATIO * 25)
# back up to activate mission
drive_base.straight(-75)
wait(500)
# move forward and drop the motor to the ground
drive_base.straight(40)
front_motor.run_target(500, 0)
drive_base.turn(20, absolute=True)
drive_base.straight(-50)
drive_base.turn(340, absolute=True)
# back away and get ready for the next mission
drive_base.straight(-600)
front_motor.run_target(500, 0)
# wait and move the motor back to 0
