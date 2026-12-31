/* The search of everything Beonux is made of. docs/RULES.md says what it does; tests/questions.json says what it must find.
   It has no page, no network and no memory: it gets the parts and gives back an order. The Rust library does the same. */
(root => {
  'use strict';
  const fold = words => words.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '').replace(/(?<![a-z0-9+])wi[ -]fi(?![a-z0-9+])/g, 'wifi');
  const single = word => word.length > 3 ? word.replace(/(?<!s)s$/, '') : word;
  const split = words => (fold(words).match(/[a-z0-9+]+/g) || []).map(single);
  const pairs = word => new Set([...word].map((letter, at) => letter + (word[at + 1] || ' ')));

  /* The words of one part, each with how much it says about the part. */
  function weigh(part, label) {
    const weights = new Map();
    const add = (words, weight) => split(words).forEach(word => weights.set(word, Math.max(weight, weights.get(word) || 0)));
    add(part.name, 10);
    add(part.words, 6);
    add(part.what, 4);
    add(`${label('kind', part.kind)} ${part.licence} ${part.language} ${label('maker', part.maker)}`, 3);
    add(`${part.source.replace(/^https?:\/\//, '')} ${part.author} ${part.why}`, 2);
    add([...part.needed_by, ...part.inside].join(' '), 1);
    return weights;
  }

  function learn(parts, label) {
    const index = new Map();
    parts.forEach((part, at) => weigh(part, label).forEach((weight, word) =>
      index.has(word) ? index.get(word).push([at, weight]) : index.set(word, [[at, weight]])));
    return index;
  }

  /* The known word most like a mistyped one: more than six in ten of their letter pairs are the same. */
  function near(word, vocabulary) {
    const mine = pairs(word);
    let best = '';
    let closest = 0.6;
    for (const other of vocabulary) {
      if (Math.abs(other.length - word.length) > 2) continue;
      const theirs = pairs(other);
      const alike = 2 * [...mine].filter(pair => theirs.has(pair)).length / (mine.size + theirs.size);
      if (alike > closest) [best, closest] = [other, alike];
    }
    return best;
  }

  function starting(word, vocabulary) {
    let low = 0;
    let high = vocabulary.length;
    while (low < high) {
      const middle = (low + high) >> 1;
      if (vocabulary[middle] < word) low = middle + 1;
      else high = middle;
    }
    let end = low;
    while (end < vocabulary.length && vocabulary[end].startsWith(word)) end += 1;
    return vocabulary.slice(low, end);
  }

  /* `label` turns a kind or a maker into the words that a person sees. The answer holds [place, score], the best first. */
  root.beonuxSearch = (parts, same, label) => {
    const index = learn(parts, label);
    const vocabulary = [...index.keys()].sort();

    /* Shares and scores are whole tenths: 0.7 and 0.5 leave a rest that puts equal answers in another order. */
    const found = word => {
      const scores = new Map();
      const take = (known, share) => (index.get(known) || []).forEach(([at, weight]) =>
        scores.set(at, Math.max(weight * share, scores.get(at) || 0)));
      take(word, 10);
      starting(word, vocabulary).forEach(longer => take(longer, 7));
      (Object.hasOwn(same, word) ? same[word] : []).forEach(other => take(other, 5));
      if (!scores.size && word.length > 3) take(near(word, vocabulary), 4);
      return scores;
    };

    return question => {
      const answers = split(question).map(found);
      if (!answers.length) return parts.map((part, at) => [at, 0]);
      return [...answers[0].keys()].filter(at => answers.every(answer => answer.has(at)))
        .map(at => [at, answers.reduce((sum, answer) => sum + answer.get(at), parts[at].direct ? 10 : 0)])
        .sort((one, two) => two[1] - one[1] || one[0] - two[0]);
    };
  };
})(globalThis);
