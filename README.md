# 🧠 Data Structures & Algorithms (Python)

A structured collection of foundational DSA problems implemented from scratch in Python. Each file explores core logic, edge cases, and time/space complexity trade-offs—comparing brute-force approaches against optimal O(n) and O(\log n) solutions without relying heavily on built-in shortcuts.

## 📋 Problem Index

| # | Problem | Core Concepts & Techniques | Optimal Complexity | File |
| :--- | :--- | :--- | :--- | :--- |
| **Q-1** | **Min, Max, 2nd & K-th Min/Max** | Linear traversal, tracking multiple bounds, selection logic | O(n) / O(n \log n) | `Q-1 (finding min, max and 2nd min, max and K-th min, max)` |
| **Q-2** | **Second Maximum Element** | Single-pass comparison, handling duplicates & negative values | O(n) | `Q-2, 2nd max ele.py` |
| **Q-3** | **Sum of Digits of a Number** | Modulo (`% 10`) and integer floor division (`// 10`) extraction | O(\log_{10} n) | `Q-3 Sum of Digits of a Number.py` |
| **Q-4** | **Fibonacci Series** | Iterative state tracking vs. recursive sequence generation | O(n) | `Q-4, Fibonacci Series.py` |
| **Q-5** | **Count Vowels & Consonants** | String traversal, case normalization, character filtering | O(n) | `Q-5 (Count Vowels & Consonants).py` |
| **Q-6** | **Reverse a String or Array** | Two-pointer in-place swapping (`left`/`right`), string prepending, slicing (`[::-1]`) | O(n) time, O(1) space | `Q-6, (Reverse a String OR Array).py` |
| **Q-7** | **Check Palindrome (Number)** | Mathematical digit reversal (`pali * 10 + digit`) without string conversion | O(\log_{10} n) | `Q-7 Check Palindrome.py` |
| **Q-8** | **Odd vs. Even Index Elements** | Stepped `range()` loops, modulo index checks, list slicing (`[0::2]`, `[1::2]`) | O(n) | `Q-8, (Difference Between Odd & Even Index Elements).py` |
| **Q-9** | **Frequency Count** | Manual hash-map (`dict`) counting vs. `collections.Counter` | O(n) | `Q-9, Frequency Count.py` |
| **Q-10** | **Remove Duplicates from Array** | Hash-set (`set`) $O(1)$ lookup optimization vs. O(n^2) nested list search | O(n) | `Q-10, Remove Duplicates from Array.py` |
| **Q-11** | **Two Sum / Target Difference** | Single-pass complement lookup using a `set` vs. O(n^2) nested loops | O(n) | `Q-11,Two Sum Problem.py` |
| **Q-12** | **Valid Anagram** | Manual frequency map decrementing vs. `Counter` and `set` edge-case analysis | O(n) | `Q-12, Anagram.py` |
| **Q-13** | **Rotate Array by K** | Three-step in-place array reversal algorithm vs. $O(n \cdot k)$ `pop`/`insert` | O(n) time, O(1) space | `Q-13 ,Rotate Array by K.py` |
| **Q-14** | **Binary Search** | Divide-and-conquer (`low`, `mid`, `high`) on sorted arrays vs. linear `enumerate` | O(\log n) | `Q-14, Binary search.py` |
| **Q-15** | **Sliding Window** *(Upcoming)* | Fixed/dynamic subarray window tracking to avoid redundant nested sums | O(n) | *In Progress* |

---

## 💡 Key Takeaways & Patterns Practiced

- **Two-Pointer Technique (`Q-6`, `Q-13`, `Q-14`):** Used for in-place array reversal, three-step cyclic rotation, and halving search spaces in Binary Search[cite: 12, 19, 20].
- **Hashing for $O(1)$ Lookups (`Q-9`, `Q-10`, `Q-11`, `Q-12`):** Replacing $O(n^2)$ nested loops with Python `set` and `dict` structures to achieve linear O(n) runtime[cite: 15, 16, 17, 18].
- **Math Over Type-Casting (`Q-3`, `Q-7`):** Manipulating integers directly using `% 10` and `// 10` instead of converting numbers to strings[cite: 13].
- **Multiple Approaches per File:** Most scripts include commented-out brute-force methods (`Method-1`) alongside optimized solutions (`Method-2` / `Method-3`) to compare complexity and edge cases directly.

## 🚀 How to Run

1. Make sure **Python 3.x** is installed.
2. Navigate to the `DSA` directory and run any file:
   ```bash
   python "Q-14, Binary search.py"
