// Note: This is a serverless function for Vercel
// In production, use a real database

const cors = (fn) => async (req, res) => {
  res.setHeader("Access-Control-Allow-Credentials", "true");
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader(
    "Access-Control-Allow-Methods",
    "GET,OPTIONS,PATCH,DELETE,POST,PUT",
  );
  res.setHeader(
    "Access-Control-Allow-Headers",
    "X-CSRF-Token, X-Requested-With, Accept, Accept-Version, Content-Length, Content-MD5, Content-Type, Date, X-Api-Version",
  );

  if (req.method === "OPTIONS") {
    res.status(200).end();
    return;
  }

  return await fn(req, res);
};

// Note: For Vercel serverless, data persists only during request lifecycle
// In production, connect to MongoDB, PostgreSQL, etc.
let contacts = [];
let idCounter = 1;

export default cors(async (req, res) => {
  const { id } = req.query;
  const contactId = parseInt(id);

  if (req.method === "GET") {
    const contact = contacts.find((c) => c.id === contactId);
    if (!contact) return res.status(404).json({ error: "Not found" });
    return res.json(contact);
  }

  if (req.method === "PUT") {
    const contact = contacts.find((c) => c.id === contactId);
    if (!contact) return res.status(404).json({ error: "Not found" });

    Object.assign(contact, {
      ...req.body,
      updatedAt: new Date().toISOString(),
    });

    return res.json(contact);
  }

  if (req.method === "DELETE") {
    const index = contacts.findIndex((c) => c.id === contactId);
    if (index === -1) return res.status(404).json({ error: "Not found" });

    const deleted = contacts.splice(index, 1);
    return res.json(deleted[0]);
  }

  res.status(405).json({ error: "Method not allowed" });
});
