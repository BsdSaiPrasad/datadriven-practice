def forward_fill(values: list) -> list:
  prev_val = None
  final_list = []
  for val in values:
    if val is not None:
      prev_val = val
      final_list.append(val)
    else:
      final_list.append(prev_val)
  return final_list
      
  
  
