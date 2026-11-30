from collections import defaultdict
def invert_dict(d: dict) -> dict:
  fin_dict = defaultdict(list)
  for k,v in d.items():
    fin_dict[str(v)].append(k)
  for values in fin_dict.values():
    values.sort()
  return dict(fin_dict)
  
  
