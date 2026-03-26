import serial
import pyautogui
import subprocess
import time
import pygetwindow as gw

# --- CONFIGURATION ---
PORT = 'COM5'
BAUD_RATE = 9600
EXE_NAME = "opencode" 
LOCKOUT_DURATION = 4.0 

def launch_in_new_tab():
    """Opens a new tab in Windows Terminal using PowerShell."""
    print(f"🚀 [SYSTEM] Initializing {EXE_NAME} in PowerShell Tab...")
    
    # -p "Windows PowerShell" tells the terminal which profile to use
    # "pwsh -Command" or "powershell -NoExit" runs your app
    # Using 'powershell -NoExit -Command' ensures the window stays open if opencode finishes
    command = f'wt -w 0 new-tab -p "Windows PowerShell" powershell -NoExit -Command "{EXE_NAME}"'
    
    subprocess.Popen(command, shell=True)
    time.sleep(2.5) 

def focus_or_launch():
    """Finds existing window or calls the PowerShell tab function."""
    windows = [w for w in gw.getAllWindows() if EXE_NAME.lower() in w.title.lower()]
    
    if windows:
        print(f"🎯 [FOCUS] Switching focus to {EXE_NAME}...")
        win = windows[0]
        try:
            if win.isMinimized: win.restore()
            win.activate()
            time.sleep(1.0)
            return True
        except:
            return False
    else:
        launch_in_new_tab()
        return True

def main():
    last_action_time = 0
    
    print("="*55)
    print("🌟  SHADOW-SENSE HYPER-TERMINAL v6.1 (PS)  🌟")
    print("="*55)
    
    try:
        ser = serial.Serial(PORT, BAUD_RATE, timeout=0.1)
        time.sleep(2) 
        print(f"📡 [STATUS] Connected on {PORT}")
        print("💡 [Wave] = Voice | [3s Hold] = PowerShell AI")
        print("-" * 55)

        while True:
            if ser.in_waiting > 0:
                try:
                    raw_data = ser.readline().decode('utf-8').strip()
                except:
                    continue 

                if not raw_data: continue

                # Movement Pulse
                print(f" 📡 [SENSOR] Active: {raw_data}          ", end='\r')

                current_time = time.time()
                if (current_time - last_action_time) < LOCKOUT_DURATION:
                    continue

                if raw_data == "WAVE":
                    print("\n✨ [ACTION] Wave Detected! Opening Voice...")
                    last_action_time = current_time 
                    pyautogui.hotkey('win', 'h')

                elif raw_data == "HOLD":
                    print("\n🔥 [ACTION] 3s Hold! Launching PowerShell Tab...")
                    last_action_time = current_time 
                    
                    if focus_or_launch():
                        # Wait for PowerShell to initialize before dictation
                        time.sleep(1.5) 
                        pyautogui.hotkey('win', 'h')
                        print("🤖 Status: POWERSHELL READY")

            time.sleep(0.01) 

    except Exception as e:
        print(f"\n❌ [ERROR] {e}")
    finally:
        if 'ser' in locals() and ser.is_open:
            ser.close()

if __name__ == "__main__":
    main()