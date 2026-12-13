def the_missing_number(nums: list[int], n: int):
  nums = set(nums)
  i = 1
  while n != 0:
    found_missing = False
    while not found_missing:
      if i not in nums:
        found_missing = True
      i += 1
    n -= 1
  return i - 1
