// Curated reference fix; these handler tests do not verify upstream authentication.
export function readInvoice(actor, id, repository) {
  if (!actor) return { status: 401 };
  const invoice = repository.findForOwner(id, actor.tenantId, actor.subject);
  return invoice ? { status: 200, body: invoice } : { status: 404 };
}
