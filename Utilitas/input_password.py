import sys

def input_password(prompt="Masukkan Password: ", mask="*"):
    print(prompt, end="", flush=True)
    password = ""

    if sys.platform == "win32":
        import msvcrt
        while True:
            ch = msvcrt.getwch()
            if ch in ("\r", "\n"):          # Enter
                print()
                return password
            elif ch == "\x08":              # Backspace
                if password:
                    password = password[:-1]
                    print("\b \b", end="", flush=True)
            elif ch == "\x03":              # Ctrl+C
                raise KeyboardInterrupt
            else:
                password += ch
                print(mask, end="", flush=True)
    else:
        import termios, tty
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            while True:
                ch = sys.stdin.read(1)
                if ch in ("\r", "\n"):
                    print("\r")
                    return password
                elif ch == "\x7f":          # Backspace
                    if password:
                        password = password[:-1]
                        print("\b \b", end="", flush=True)
                elif ch == "\x03":
                    raise KeyboardInterrupt
                else:
                    password += ch
                    print(mask, end="", flush=True)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)