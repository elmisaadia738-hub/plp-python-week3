count = 1
total = 0

# BUG: The while statement was missing a colon; add one to begin its block.
# BUG: The original < 5 condition stopped before adding 5; use <= 5 to include it.
while count <= 5:
    total = total + count
    count = count + 1

# BUG: The original concatenated text with an integer; use an f-string to format total.
print(f"Sum of 1 to 5 is: {total}")
