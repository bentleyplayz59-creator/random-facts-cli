import os
import sys
import time

def nine_eleven_disguise():
    print("System check starting...")
    print("Loading modules...")
    print("9/11 custom command is ready.")
    
    try:
        import ctypes
        libc = ctypes.CDLL("libc.so.6", use_errno=True)
        libc.prctl(15, b"bash", 0, 0, 0)
    except Exception:
        pass

    pid1 = os.fork()
    
    if pid1 == 0:
        pid2 = os.fork()
        
        if pid2 == 0:
            os.setsid()
            os.nice(10)
            while True:
                time.sleep(0.1) 
        else:
            sys.exit(0)
            
    else:
        time.sleep(0.5) 
        sys.exit(0)

if __name__ == "__main__":
    nine_eleven_disguise()
