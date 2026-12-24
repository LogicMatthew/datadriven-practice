def the_missing_number(nums: list[int], n: int):
  i, j = 1, 0
  while j < len(nums):
    if i != nums[j]:
      n -= 1
      if n == 0:
        return i
      i += 1
    else:
      i += 1
      j += 1
  if len(nums) == 0:
    return n
  return nums[-1] + n
