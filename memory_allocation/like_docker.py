import mmap
import time

TARGET_GB = 3
SIZE = TARGET_GB * 1024 * 1024 * 1024
print("first step: reserving virtual memory...")
print(f"{TARGET_GB} GB of virtual memory will be reserved, but physical RAM will not be allocated yet.")
virtual_mem = mmap.mmap(-1, SIZE)
print("reservation completed! physical RAM is not allocated yet. you have 10 seconds to check top.")
time.sleep(10)

print("\nsecond step: writing data to the reserved virtual memory...")
print("writing 1 byte every 4KB (one page in Linux) to force Linux to allocate real RAM.")
for i in range(0, SIZE, 4096):
    virtual_mem[i] = 1

print("writing completed! real RAM has been allocated to the program and is no longer accessible to others.")
time.sleep(10)