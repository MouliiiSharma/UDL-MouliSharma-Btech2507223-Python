import threading
import queue
import time
import random
from collections import deque
from Encode_decode import encode, decode

# 1. Queue
data_queue = queue.Queue()

# 2. Sensor function
def sensor_function(is_running):
    """
    Generate random value every 100ms
    Encode and put into queue
    """
    print("Sensor running...")
    while is_running():
        # Generate random value
        value = random.randint(0, 65535)
        
        # Encode and put into queue
        high, low = encode(value)
        data_queue.put((high, low))
        
        # 100ms delay
        time.sleep(0.1)

# 3. Monitor function
def monitor_function(is_running, stats):
    """
    Read from queue
    Decode value
    Maintain last 10 values
    Calculate running average
    Add warnings
    """
    print("Monitor running...")
    last_10_values = deque(maxlen=10)
    
    while is_running() or not data_queue.empty():
        try:
            # Read from queue (with timeout to check is_running)
            high, low = data_queue.get(timeout=0.2)
            
            # Decode value
            value = decode(high, low)
            
            # Maintain last 10 values
            last_10_values.append(value)
            
            # Calculate running average
            avg = sum(last_10_values) / len(last_10_values)
            
            # Add warnings
            warning = ""
            if avg > 50000:
                warning = " *** WARNING: HIGH AVERAGE ***"
                stats["warnings"] += 1
            elif avg < 10000:
                warning = " *** WARNING: LOW AVERAGE ***"
                stats["warnings"] += 1
                
            stats["processed"] += 1
            
            print(f"Value: {value:5d} | Moving Avg (last {len(last_10_values)}): {avg:8.2f}{warning}")
            
        except queue.Empty:
            continue

# 4 & 5. Threading and Stopping logic
if __name__ == "__main__":
    running = True
    def check_running(): return running
    
    stats = {"processed": 0, "warnings": 0}
    
    # Threading
    sensor_thread = threading.Thread(target=sensor_function, args=(check_running,))
    monitor_thread = threading.Thread(target=monitor_function, args=(check_running, stats))
    
    sensor_thread.start()
    monitor_thread.start()
    
    # Stopping logic (Stop after 20 seconds)
    print("Main program will run for 20 seconds...")
    time.sleep(20)
    
    print("\nStopping threads...")
    running = False
    
    sensor_thread.join()
    monitor_thread.join()
    
    # Print final statistics
    print("\n=== FINAL STATISTICS ===")
    print(f"Total Values Processed: {stats['processed']}")
    print(f"Total Warnings Issued:  {stats['warnings']}")
    print("Program Finished.")
