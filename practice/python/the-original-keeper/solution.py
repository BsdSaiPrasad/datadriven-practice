def dedup_preserve_order(items: list) -> list:
  items_set = set()
  uniq_list = []
  for item in items:
    if item not in items_set:
      uniq_list.append(item)
      items_set.add(item)
  return uniq_list
    
      
      
  
