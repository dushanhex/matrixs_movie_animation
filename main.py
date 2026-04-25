import random
import time
import os
import shutil

def matrix_rain():
    chars = "アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン0123456789"
    
    terminal_size = shutil.get_terminal_size()
    width = terminal_size.columns
    height = terminal_size.lines - 1

    drops = [random.randint(-height, 0) for _ in range(width // 2)]
    speeds = [random.randint(1, 3) for _ in range(width // 2)]
    trails = [[" "] * height for _ in range(width // 2)]

    os.system("clear" if os.name == "posix" else "cls")
    print("\033[?25l", end="")  # Hide cursor

    try:
        while True:
            for col, drop in enumerate(drops):
                x = col * 2

                # Draw trail
                for row in range(height):
                    char = trails[col][row]
                    if char != " ":
                        dist = drop - row
                        if dist == 0:
                            print(f"\033[{row+1};{x+1}H\033[1;97m{char}", end="")  # Bright white head
                        elif dist < 5:
                            print(f"\033[{row+1};{x+1}H\033[1;32m{char}", end="")  # Bright green
                        elif dist < 15:
                            print(f"\033[{row+1};{x+1}H\033[0;32m{char}", end="")  # Green
                        else:
                            print(f"\033[{row+1};{x+1}H\033[2;32m{char}", end="")  # Dim green

                # Add new char at drop position
                if 0 <= drop < height:
                    new_char = random.choice(chars)
                    trails[col][drop] = new_char

                # Erase tail
                tail = drop - 20
                if 0 <= tail < height:
                    trails[col][tail] = " "
                    print(f"\033[{tail+1};{x+1}H ", end="")

                drops[col] += speeds[col]
                if drops[col] > height + 20:
                    drops[col] = random.randint(-height, 0)
                    speeds[col] = random.randint(1, 3)

            print(end="", flush=True)
            time.sleep(0.05)

    except KeyboardInterrupt:
        os.system("clear" if os.name == "posix" else "cls")
        print("\033[?25h", end="")  # Restore cursor
        print("Exited the Matrix. 💊")

matrix_rain()