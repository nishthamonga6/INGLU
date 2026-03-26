// In-memory storage (for demo - use database for production)
let contacts = [];
let idCounter = 1;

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

export default cors(async (req, res) => {
  if (req.method === "GET") {
    return res.status(200).json(contacts);
  }

  if (req.method === "POST") {
    const { name, email, phone, address, city, category } = req.body;

    if (!name || !email || !phone) {
      return res.status(400).json({ error: "Missing required fields" });
    }

    const newContact = {
      id: idCounter++,
      name,
      email,
      phone,
      address: address || "",
      city: city || "",
      category: category || "Personal",
      createdAt: new Date().toISOString(),
    };

    contacts.push(newContact);
    return res.status(201).json(newContact);
  }

  res.status(405).json({ error: "Method not allowed" });
});
