// Synthetic fixture: identity has already been validated by upstream middleware.
export function readInvoice(actor, id, repository) {
  if (!actor) return { status: 401 };
  const invoice = repository.findById(id);
  return invoice ? { status: 200, body: invoice } : { status: 404 };
}
