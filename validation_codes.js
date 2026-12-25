function validateEntries(values) {
  const max = rounds[roundIndex];

  for (let i = 0; i < values.length; i++) {
    if (
      values[i] === "" ||
      !Number.isInteger(Number(values[i])) ||
      Number(values[i]) < 0 ||
      Number(values[i]) > max
    ) {
      $("entryError").textContent =
        `Enter a whole number from 0 to ${max} for every player.`;
      return false;
    }
  }

  const total = values.reduce(
    (sum, value) => sum + Number(value), 0
  );

  // Predictions cannot equal the number of cards
  if (stage === "predictions" && total === max) {
    $("entryError").textContent =
      `The total of all predictions cannot equal ${max}.`;
    return false;
  }

  // Achieved tricks cannot exceed the number of cards
  if (stage === "actual" && total > max) {
    $("entryError").textContent =
      `The total of all achieved tricks cannot be more than ${max}.`;
    return false;
  }

  return true;
}