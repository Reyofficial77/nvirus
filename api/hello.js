import { put } from '@vercel/blob';
export const config = { api: { bodyParser: false } };
export default async function h(req, res) {
  const chunks = [];
  for await (const c of req) chunks.push(c);
  const raw = Buffer.concat(chunks).toString() || '{}';
  await put(`hosts/${Date.now()}.json`, raw, { access: 'public', addRandomSuffix: true });
  res.status(200).json({ ok: true });
}