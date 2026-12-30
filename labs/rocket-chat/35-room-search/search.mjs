export class Search {
  #ticket = 0;
  #pending = null;
  #rows = [];
  #context;

  switchTo(host, room) {
    const next = JSON.stringify([host, room]);
    if (next !== this.#context) {
      this.#context = next;
      this.#rows = [];
      this.#pending = null;
    }
  }

  get results() {
    return [...this.#rows];
  }

  async search(query, fetchMessages) {
    if (!this.#context) throw new Error('Select a host and room first');
    if (!query.trim()) {
      this.#pending = null;
      this.#rows = [];
      return true;
    }
    const ticket = ++this.#ticket;
    this.#pending = ticket;
    try {
      const rows = await fetchMessages(...JSON.parse(this.#context), query);
      if (this.#pending !== ticket) return false;
      this.#rows = [...rows];
      return true;
    } finally {
      if (this.#pending === ticket) this.#pending = null;
    }
  }
}
