# 1. Why can't 2850 fit in one byte? What is the maximum value a single byte can hold, and why?

A single byte has 8 bits, so it can store values from 0 to 255 only.
The maximum value is 255 because all 8 bits set to 1 gives:

```text id="m9lh9t"
11111111 = 255
```

Since 2850 is much bigger than 255, it cannot fit inside one byte and needs to be split into two bytes.

---

# 2. For value = 2850, show step-by-step what “value >> 8” and “value & 0xFF” give you.

For `value = 2850`:

```python id="w1hv1x"
high = value >> 8
```

This shifts the bits 8 places to the right and gives:

```text id="m5u5ua"
high = 11
```

Then:

```python id="q6vv3r"
low = value & 0xFF
```

`0xFF` means 255 in hexadecimal.
This keeps only the last 8 bits and gives:

```text id="fpk30d"
low = 34
```

So after encoding:

```text id="b6k9d5"
High = 11
Low = 34
```

---

# 3. Explain what “(high << 8) | low” do during decoding. How do they reverse what encode() did?

`high << 8` moves the high byte back to its original position by shifting it 8 bits to the left.
After that, `| low` adds the low byte back together with it.

So decoding combines the two separated bytes and rebuilds the original number.

Example:

```text id="e8t6li"
(11 << 8) | 34 = 2850
```

This reverses the splitting done in `encode()`.

---

# 4. What is the difference between a running average of the last 10 values and the total average of all values so far? Why does it matter for live data?

A running average of the last 10 values only looks at recent data, so it changes quickly when new sensor values come in.

A total average uses all values from the beginning, so older values also affect the result.

For live sensor data, the running average is more useful because it shows the current trend and reacts faster to sudden changes.

---

# 5. Why use queue.Queue between threads instead of a plain Python list?

`queue.Queue` is thread-safe, which means multiple threads can safely add and remove data without causing problems.

A normal Python list can create issues if two threads try to access it at the same time.

Using `queue.Queue` makes communication between the sensor thread and monitor thread safer and more reliable.
