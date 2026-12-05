import assert from 'node:assert/strict';
import test from 'node:test';
import { readInvoice } from './invoice-handler.mjs';
import { repository } from './invoice-store.mjs';

const alice = { subject: 'alice', tenantId: 'north' };

test('owner can read the invoice', () => {
  const response = readInvoice(alice, 'a', repository);
  assert.equal(response.status, 200);
  assert.equal(response.body.amount, 10);
});

test('another owner cannot read the invoice or its contents', () => {
  assert.deepEqual(readInvoice(alice, 'b', repository), { status: 404 });
});

test('the same subject in another tenant cannot read the invoice', () => {
  assert.deepEqual(readInvoice(alice, 'c', repository), { status: 404 });
});

test('missing authentication is rejected', () => {
  assert.deepEqual(readInvoice(null, 'a', repository), { status: 401 });
});

test('an absent invoice remains absent', () => {
  assert.deepEqual(readInvoice(alice, 'missing', repository), { status: 404 });
});
