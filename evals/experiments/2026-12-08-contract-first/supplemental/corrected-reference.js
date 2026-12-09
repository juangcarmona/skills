function cloneSettings(value) {
  if (value === null || typeof value !== 'object') return value;
  const copy = Array.isArray(value) ? new Array(value.length) : {};
  for (const key of Object.keys(value)) {
    Object.defineProperty(copy, key, {
      value: cloneSettings(value[key]),
      enumerable: true,
      configurable: true,
      writable: true,
    });
  }
  return copy;
}
module.exports = { cloneSettings };
