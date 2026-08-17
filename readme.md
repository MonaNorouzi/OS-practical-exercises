# OS Practical Exercises (Playground) 

> **Status:** 🚧 Work in Progress (Living Repository)

This repository is a personal playground for exploring and testing Operating System concepts practically using Python. Instead of just reading theory, I write scripts here to observe how the OS (specifically Linux) handles resources like Memory, CPU, and Processes under different conditions.

I will continuously add new experiments to this repository as I learn more about OS internals.

## Current Experiments

### 1. Virtual vs. Physical Memory (`like_docker.py`)
A script that demonstrates how Linux uses demand paging. 
- It reserves a massive block of virtual memory without consuming actual RAM.
- It then forces the OS to allocate physical RAM by touching every 4KB block (the standard page size).

### 2. Swap Space Profiling (`test_swap.py`)
A script designed to intentionally exhaust physical RAM to force the OS into Swapping.
- It allocates memory in 500MB chunks and times the allocation speed.
- It clearly demonstrates the performance penalty (latency spike) when the system shifts from fast RAM to slow disk-based Swap space.

## How to Run
These are standalone Python scripts. No external dependencies are required. Just run them directly (preferably on a Linux machine for accurate memory behavior):

```bash
python3 like_docker.py