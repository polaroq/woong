// a stand-in for the platform's window.claude with an in-memory db that behaves like the documented one (collection/doc, add/update/delete, onSnapshot)
module.exports = () => {
  const store = new Map(), subs = new Set(); let seq = 0;
  const copy = d => JSON.parse(JSON.stringify(d));
  const snapDoc = id => Object.freeze({ id, exists: store.has(id), data: () => store.has(id) ? Object.freeze(copy(store.get(id))) : undefined, metadata: { fromCache: false, hasPendingWrites: false } });
  const emit = () => { const ids = [...store.keys()].sort(); const snap = { docs: ids.map(snapDoc), size: ids.length, empty: !ids.length, docChanges: () => [], metadata: { fromCache: false, hasPendingWrites: false } }; subs.forEach(f => setTimeout(() => f(snap), 0)); };
  const fail = () => { if (window.__failWrites) throw { code: 'unavailable', message: 'mock failure' }; };
  const docRef = id => ({ id, path: 'marks/' + id, get: async () => snapDoc(id),
    set: async d => { fail(); if (typeof d !== 'object' || Array.isArray(d)) throw { code: 'invalid_argument', message: 'body' }; store.set(id, copy(d)); emit(); },
    update: async d => { fail(); if (!store.has(id)) throw { code: 'invalid_argument', message: 'no such document' }; store.set(id, Object.assign({}, store.get(id), copy(d))); emit(); },
    delete: async () => { fail(); store.delete(id); emit(); } });
  const coll = { path: 'marks', limit() { return coll; }, where() { return coll; }, orderBy() { return coll; },
    onSnapshot(next, err) { window.__subs = (window.__subs || 0) + 1; subs.add(next); setTimeout(emit, 40); return () => subs.delete(next); },
    doc: id => docRef(id || 'm' + String(++seq).padStart(4, '0')), add: async d => { const r = coll.doc(); await r.set(d); return r; } };
  const db = Object.freeze({ collection: p => { if (p !== 'marks') throw new TypeError('collection path ' + p); return coll; }, doc: p => { const m = /^marks\/([\w.~:@+-]+)$/.exec(p); if (!m) throw new TypeError('document path ' + p); return docRef(m[1]); } });
  window.__store = store;
  window.claude = { use: name => new Promise(r => setTimeout(() => r(name === 'db' && !window.__noDb ? db : null), window.__dbDelay || 250)) };
};
