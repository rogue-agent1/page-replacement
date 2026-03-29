#!/usr/bin/env python3
"""Page replacement — FIFO, LRU, Optimal."""
import sys
from collections import OrderedDict

def fifo(pages, frames):
    memory = []; faults = 0
    for p in pages:
        if p not in memory:
            faults += 1
            if len(memory) >= frames: memory.pop(0)
            memory.append(p)
    return faults

def lru(pages, frames):
    memory = OrderedDict(); faults = 0
    for p in pages:
        if p in memory:
            memory.move_to_end(p)
        else:
            faults += 1
            if len(memory) >= frames: memory.popitem(last=False)
            memory[p] = True
    return faults

def optimal(pages, frames):
    memory = []; faults = 0
    for i, p in enumerate(pages):
        if p not in memory:
            faults += 1
            if len(memory) >= frames:
                future = {m: len(pages) for m in memory}
                for j in range(i+1, len(pages)):
                    if pages[j] in future and future[pages[j]] == len(pages):
                        future[pages[j]] = j
                victim = max(memory, key=lambda m: future[m])
                memory.remove(victim)
            memory.append(p)
    return faults

if __name__ == "__main__":
    frames = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    pages = [7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1]
    print(f"Page reference string: {pages}")
    print(f"Frames: {frames}\n")
    for name, algo in [("FIFO", fifo), ("LRU", lru), ("Optimal", optimal)]:
        f = algo(pages, frames)
        print(f"  {name:>8}: {f} page faults ({f*100//len(pages)}% miss rate)")
