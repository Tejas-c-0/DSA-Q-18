# 🚀 Day 18 – Maximum Product Subarray

## 📌 Problem

Given an integer array `nums`, find the contiguous subarray within the array that has the largest product, and return the product.

### Example

```python
Input: nums = [2,3,-2,4]
Output: 6
```

Explanation:

```python
[2,3] = 6
```

---

# 💡 Approach

This problem is different from Maximum Subarray because multiplication with negative numbers can change the result completely.

At every index, we track:

* `current_max` → maximum product ending at current index
* `current_min` → minimum product ending at current index

Why track minimum?
👉 A negative number multiplied by another negative number can become a large positive product.

---

# ⚙️ Python Solution

```python
class Solution:
    def maxProduct(self, nums):
        current_max = nums[0]
        current_min = nums[0]
        result = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            temp_max = max(num, current_max * num, current_min * num)
            current_min = min(num, current_max * num, current_min * num)
            current_max = temp_max

            result = max(result, current_max)

        return result
```

---

# 🧠 Dry Run

Input:

```python
[2,3,-2,4]
```

| Index | Element | Current Max | Current Min | Result |
| ----- | ------- | ----------- | ----------- | ------ |
| 0     | 2       | 2           | 2           | 2      |
| 1     | 3       | 6           | 3           | 6      |
| 2     | -2      | -2          | -12         | 6      |
| 3     | 4       | 4           | -48         | 6      |

Final Answer:

```python
6
```

---

# ⏱️ Complexity Analysis

| Complexity       | Value |
| ---------------- | ----- |
| Time Complexity  | O(n)  |
| Space Complexity | O(1)  |

---

# 🧠 Key Learning

This problem teaches:

* Dynamic tracking of both maximum and minimum values
* Handling negative numbers carefully
* Why multiplication problems behave differently from sum problems

Maximum Product Subarray is a strong interview problem because it tests edge-case handling and state management.

---

# ⚠️ Important Insight

Unlike Kadane’s Algorithm for sums, product-based problems require tracking both extremes because signs can flip.

---

# 🔗 LeetCode

Maximum Product Subarray – LeetCode #152

---

# 📈 Progress Log

✅ Day 18 of DSA Journey

