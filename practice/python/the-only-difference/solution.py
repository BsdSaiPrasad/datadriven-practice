def mismatched_words(sentence_a: str, sentence_b: str) -> list[str]:
  a_split = sentence_a.split()
  b_split = sentence_b.split()
  final_list = []
  for a in a_split:
    if a not in b_split:
      final_list.append(a)
  for b in b_split:
    if b not in a_split:
      final_list.append(b)
      
  return final_list
      
      
