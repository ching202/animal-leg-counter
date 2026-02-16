# Animal Leg Counter (Python)

## Problem
Given an array/list of animal names (strings), return the count of animals that have **exactly four legs**.

### Known Leg Counts
- **4 legs:** lion, deer, elephant, horse, dog, cat  
- **2 legs:** monkey, parrot, ostrich  
- **0 legs:** snake, worm  
- **>4 legs:** spider, ant, centipede  

## Clarifying Assumptions
- Matching is **case-insensitive** (inputs are normalized to lowercase).
- **Unknown animals** (not in the provided list) are ignored.
- **Empty or invalid input** returns `0`.
- Non-string entries inside the list are ignored.

## Approach
Use a dictionary (hash map) of `animal -> legCount` for O(1) lookup.
Loop once through the input and count animals where `legCount == 4`.

## Diagram / Flowchart
See: `diagrams/flowchart_count_four_legged.png`

## How to Run Tests
```bash
pip install -r requirements.txt
pytest -q
