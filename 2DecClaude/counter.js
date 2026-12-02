function countWords(text) {
  const counts = {};
  const words = text.toLowerCase().split(/\s+/);
  for (const word of words) {
    if (!word) continue;
    counts[word] = (counts[word] || 0) + 1;
  }
  return counts;
}

const sample = "the quick brown fox jumps over the lazy dog";
console.log(countWords(sample));
