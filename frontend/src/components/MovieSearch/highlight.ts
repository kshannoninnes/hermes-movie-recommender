export function splitByMatch(title: string, queryText: string) {
  const trimmedQueryText = queryText.trim();
  if (!trimmedQueryText) return [{ text: title, isMatch: false }];

  const lowerTitle = title.toLowerCase();
  const lowerQueryText = trimmedQueryText.toLowerCase();

  const startIndex = lowerTitle.indexOf(lowerQueryText);
  if (startIndex < 0) return [{ text: title, isMatch: false }];

  const endIndex = startIndex + trimmedQueryText.length;

  const prefixText = title.slice(0, startIndex);
  const matchText = title.slice(startIndex, endIndex);
  const suffixText = title.slice(endIndex);

  return [
    ...(prefixText ? [{ text: prefixText, isMatch: false }] : []),
    { text: matchText, isMatch: true },
    ...(suffixText ? [{ text: suffixText, isMatch: false }] : []),
  ];
}