import time
import random

print("IoT LDR-LED Simulation Started...\n")

while True:
    # Simulate LDR value (0 to 1023 like Arduino)
    ldr_value = random.randint(0, 1023)

    print(f"LDR Value: {ldr_value}")

    if ldr_value < 500:
        print("🌙 Dark detected → LED ON")
    else:
        print("☀️ Bright detected → LED OFF")

    print("-" * 30)
    time.sleep(2)
