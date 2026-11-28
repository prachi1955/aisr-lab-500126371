from controller import Robot

# Create robot instance
robot = Robot()

# Simulation time step
TIME_STEP = int(robot.getBasicTimeStep())

# Get wheel motors
left_motor = robot.getDevice("left wheel motor")
right_motor = robot.getDevice("right wheel motor")

# Set motors to velocity-control mode
left_motor.setPosition(float("inf"))
right_motor.setPosition(float("inf"))

left_motor.setVelocity(0.0)
right_motor.setVelocity(0.0)

# Get the 8 proximity sensors
proximity_sensors = []

for i in range(8):
    sensor = robot.getDevice(f"ps{i}")
    sensor.enable(TIME_STEP)
    proximity_sensors.append(sensor)

# Maximum wheel speed for e-puck
MAX_SPEED = 6.28

while robot.step(TIME_STEP) != -1:

    # Read proximity sensors
    ps = [sensor.getValue() for sensor in proximity_sensors]

    # Default behaviour: move forward
    left_speed = 0.6 * MAX_SPEED
    right_speed = 0.6 * MAX_SPEED

    # Front sensors detect an obstacle
    front_obstacle = (
        ps[0] > 80
        or ps[7] > 80
        or ps[1] > 100
        or ps[6] > 100
    )

    if front_obstacle:

        # Compare obstacles on left and right
        left_obstacle = ps[5] + ps[6] + ps[7]
        right_obstacle = ps[0] + ps[1] + ps[2]

        if left_obstacle > right_obstacle:
            # Turn right
            left_speed = 0.5 * MAX_SPEED
            right_speed = -0.3 * MAX_SPEED
        else:
            # Turn left
            left_speed = -0.3 * MAX_SPEED
            right_speed = 0.5 * MAX_SPEED

    # Apply wheel velocities
    left_motor.setVelocity(left_speed)
    right_motor.setVelocity(right_speed)