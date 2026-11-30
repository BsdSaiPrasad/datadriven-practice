from collections import Counter


def most_frequent(items: list) -> list:
  if not items:
    return []
  max_list = []
  count_items = Counter(items)
  max_val = max(count_items.values())
  for key, val in count_items.items():
    if val == max_val:
      max_list.append(key)
  return sorted(max_list)
