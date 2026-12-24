import { put } from '@vercel/blob';
export const config = { api: { bodyParser: false } };
export default async function u(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  const name = Buffer.from(req.headers['x-nvirus-name'] || 'file', 'base64').toString();
  const key  = req.headers['x-nvirus-key'] || '';
  const host = req.headers['x-nvirus-host'] || 'unknown';
  const chunks = [];
  for await (const c of req) chunks.push(c);
  const blob = await put(`files/${host}/${Date.now()}-${name.replace(/[/\\]/g, '_')}`,
                         Buffer.concat(chunks), { access: 'public', addRandomSuffix: true });
  await put(`keys/${Date.now()}-${name.replace(/[/\\]/g, '_')}.txt`,
            `${name}\n${key}`, { access: 'public', addRandomSuffix: true });
  res.status(200).json({ ok: true, url: blob.url });
}