# basic 

velocity = 10 # meters per second
time = 0      # seconds
distance = 0  # meters

# Simulate 10 seconds of motion
while time < 10:
    distance = distance + velocity
    time = time + 1
    print(f"Time: {time}s | Distance: {distance}m")
    