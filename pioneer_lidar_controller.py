from controller import Robot
import math

robot = Robot()
TIME_STEP = int(robot.getBasicTimeStep())

# Motors
left_motor = robot.getDevice("left wheel")
right_motor = robot.getDevice("right wheel")

left_motor.setPosition(float("inf"))
right_motor.setPosition(float("inf"))

left_motor.setVelocity(0.0)
right_motor.setVelocity(0.0)

# LiDAR
lidar = robot.getDevice("Sick LMS 291")
lidar.enable(TIME_STEP)

MAX_SPEED = 8.0

print("Pioneer LiDAR navigation started")

while robot.step(TIME_STEP) != -1:

    ranges = list(lidar.getRangeImage())

    if len(ranges) == 0:
        continue

    # Replace infinity with a large distance
    ranges = [
        10.0 if math.isinf(r) else r
        for r in ranges
    ]

    n = len(ranges)
    center = n // 2

    # Divide scan into left, front and right regions
    left_region = ranges[
        int(0.60 * n):int(0.85 * n)
    ]

    front_region = ranges[
        int(0.40 * n):int(0.60 * n)
    ]

    right_region = ranges[
        int(0.15 * n):int(0.40 * n)
    ]

    left_distance = min(left_region)
    front_distance = min(front_region)
    right_distance = min(right_region)

    # Normal behaviour: move forward
    left_speed = 5.0
    right_speed = 5.0

    # Obstacle directly ahead
    if front_distance < 0.8:

        # Turn toward the side with more free space
        if left_distance > right_distance:
            left_speed = -2.5
            right_speed = 5.0
        else:
            left_speed = 5.0
            right_speed = -2.5

    # Obstacle mainly on left
    elif left_distance < 0.5:
        left_speed = 5.0
        right_speed = 2.0

    # Obstacle mainly on right
    elif right_distance < 0.5:
        left_speed = 2.0
        right_speed = 5.0

    left_motor.setVelocity(left_speed)
    right_motor.setVelocity(right_speed)