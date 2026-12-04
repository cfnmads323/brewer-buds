const KEY = "brewer-buds:gallery";

export function loadGallery() {
  try {
    const list = JSON.parse(localStorage.getItem(KEY) || "[]");
    return Array.isArray(list) ? list : [];
  } catch {
    return [];
  }
}

function write(list) {
  try {
    localStorage.setItem(KEY, JSON.stringify(list));
    return true;
  } catch {
    return false; // storage full or blocked
  }
}

// entry: { id, name, drink, createdAt }. Returns true when saved.
export function addDrink(entry) {
  return write([entry, ...loadGallery()]);
}

// Returns the updated list so the page can re-render from it
export function removeDrink(id) {
  const list = loadGallery().filter((d) => d.id !== id);
  write(list);
  return list;
}