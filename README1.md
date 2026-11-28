# Mission 07: Humongous Fungus

## Summary

This Pybricks program runs a robot mission associated with **Mission 07: Biocentric Architecture**. It initializes the hub, gyro, motors, color sensors, and a `DriveBase`, then waits for the gyro to become ready before starting.

## What the Robot Does

1. Waits for the gyro to stabilize and enables it for driving.
2. Displays the hub name and configured custom gear ratio.
3. Moves forward 200 mm to clear the starting jig.
4. Moves to the mission coordinates and turns north.
5. Moves forward, raises the front motor attachment, and backs up to activate the mission mechanism.
6. Moves forward again and lowers the motor attachment.
7. Turns 20 degrees, backs up, turns back to 340 degrees, and backs away approximately 600 mm.
8. Returns the front motor to its zero position.

## Hardware

- Hub: `PrimeHub`
- Left wheel motor: Port A
- Right wheel motor: Port E
- Front motor: Port D
- Rear motor: Port C
- Left color sensor: Port B
- Right color sensor: Port F

The wheel diameter is 85.5 mm and the wheel track is 141.7 mm.
