#!/usr/bin/env python3
"""page_replace - Page replacement simulation."""
import argparse
from collections import OrderedDict

def fifo(pages, frames):
    memory, faults, queue = set(), 0, []
    for page in pages:
        if page not in memory:
            faults += 1
            if len(memory) >= frames:
                evict = queue.pop(0); memory.remove(evict)
            memory.add(page); queue.append(page)
    return faults

def lru(pages, frames):
    memory, faults = OrderedDict(), 0
    for page in pages:
        if page in memory:
            memory.move_to_end(page)
        else:
            faults += 1
            if len(memory) >= frames:
                memory.popitem(last=False)
            memory[page] = True
    return faults

def optimal(pages, frames):
    memory, faults = set(), 0
    for i, page in enumerate(pages):
        if page not in memory:
            faults += 1
            if len(memory) >= frames:
                future = {}
                for m in memory:
                    try: future[m] = pages[i+1:].index(m)
                    except ValueError: future[m] = float('inf')
                evict = max(future, key=future.get)
                memory.remove(evict)
            memory.add(page)
    return faults

def main():
    p = argparse.ArgumentParser(description="Page replacement simulation")
    p.add_argument("pages", nargs="+", type=int, help="Page reference string")
    p.add_argument("-f", "--frames", type=int, default=3)
    p.add_argument("-a", "--algorithm", choices=["fifo", "lru", "optimal", "all"], default="all")
    args = p.parse_args()
    algos = {"fifo": fifo, "lru": lru, "optimal": optimal}
    if args.algorithm == "all":
        for name, fn in algos.items():
            faults = fn(args.pages, args.frames)
            rate = faults / len(args.pages) * 100
            print(f"  {name:>8s}: {faults} faults ({rate:.1f}%)")
    else:
        faults = algos[args.algorithm](args.pages, args.frames)
        print(f"{faults} page faults")

if __name__ == "__main__":
    main()
