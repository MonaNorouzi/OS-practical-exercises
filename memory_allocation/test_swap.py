import time
import sys

TOTAL_GB = 7

CHUNK_MB = 500
CHUNK_BYTES = CHUNK_MB * 1024 * 1024
TOTAL_CHUNKS = int((TOTAL_GB * 1024) // CHUNK_MB)

print(f"start {TOTAL_GB} GB ===")
#print(f"your free RAM is about 7 GB, so you should see the swap performance after block 14.\n")

allocated_data = []
start_total_time = time.time()

for i in range(TOTAL_CHUNKS):
    start_chunk = time.time()

    chunk = bytearray(CHUNK_BYTES)
   
    for j in range(0, CHUNK_BYTES, 1024 * 1024):
        chunk[j] = 1
        
    allocated_data.append(chunk)
    
    end_chunk = time.time()
    chunk_time = end_chunk - start_chunk
    
    current_allocated_gb = ((i + 1) * CHUNK_MB) / 1024
    print(f"[{current_allocated_gb:.1f} GB] {chunk_time:.4f} seconds")
    time.sleep(0.05)

end_total_time = time.time()
print(f"\n=== Test completed! Total time: {end_total_time - start_total_time:.2f} seconds ===")