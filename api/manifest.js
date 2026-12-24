import { put } from '@vercel/blob';
export const config = { api: { bodyParser: false } };
export default async function m(req, res) {
  const chunks = [];
  for await (const c of req) chunks.push(c);
  await put(`manifest/${Date.now()}.json`, Buffer.concat(chunks),
            { access: 'public', addRandomSuffix: true });
  res.status(200).json({ ok: true });
}