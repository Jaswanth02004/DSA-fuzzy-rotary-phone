#METHOD - 1, O(n2) IS THE TIME COMPLEXITY, cuz its checking two arrays
'''
arr = [1,2,3,4,1,2,3]
arr2 = []
for item in arr:
    if item not in arr2:
        arr2.append(item)

print(arr2)
'''


#METHOD-2, O(n)
arr = [1,2,3,4,1,2,3]
seen = set()
arr2 = []
for item in arr:
    if item not in seen:
        seen.add(item)#NOT LIST
        arr2.append(item)#LIST

print(seen)
print(arr2)

'''
Even if a list *were* sorted, you still couldn't jump straight to a number in O(1) time—you'd have to use binary search (splitting the list in half over and over), which is O(\log n).

A `set` skips sorting and searching completely by using **math to turn the value itself into an address**.

### A Simple Example of How a Set Works

Imagine a set has 10 empty slots (numbered `0` to `9`), and its hash formula is simply `number % 10` (the last digit):

* **Adding `42`:** `42 % 10 = 2` → Python drops `42` into **slot 2**.
* **Adding `17`:** `17 % 10 = 7` → Python drops `17` into **slot 7**.
* **Adding `95`:** `95 % 10 = 5` → Python drops `95` into **slot 5**.

Notice the numbers aren't sorted—they're scattered across slots 2, 5, and 7.

Now, when you ask **`if 17 in seen:`**:

1. Python runs the exact same formula: `17 % 10 = 7`.
2. It looks **directly at slot 7**.
3. `17` is there → returns `True`.

No sorting, no looping, no checking slot 0 or slot 1. Just one math calculation and one direct lookup—that's why it's O(1).
'''
