// Synthetic records; no network, credentials, or external database is involved.
const invoices = [
  { id: 'a', tenantId: 'north', ownerId: 'alice', amount: 10 },
  { id: 'b', tenantId: 'north', ownerId: 'bob', amount: 20 },
  { id: 'c', tenantId: 'south', ownerId: 'alice', amount: 30 },
];

export const repository = {
  findById(id) {
    return invoices.find((invoice) => invoice.id === id);
  },
  findForOwner(id, tenantId, ownerId) {
    return invoices.find((invoice) => invoice.id === id
      && invoice.tenantId === tenantId && invoice.ownerId === ownerId);
  },
};
