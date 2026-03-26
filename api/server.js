import express from "express";
import cors from "cors";
import dotenv from "dotenv";

dotenv.config();

const app = express();
const PORT = process.env.PORT || 5000;

// Middleware
app.use(cors());
app.use(express.json());

// In-memory database (can be replaced with real DB)
let contacts = [];
let idCounter = 1;

// Routes
app.get("/api/contacts", (req, res) => {
  res.json(contacts);
});

app.post("/api/contacts", (req, res) => {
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
  res.status(201).json(newContact);
});

app.get("/api/contacts/:id", (req, res) => {
  const contact = contacts.find((c) => c.id === parseInt(req.params.id));
  if (!contact) return res.status(404).json({ error: "Not found" });
  res.json(contact);
});

app.put("/api/contacts/:id", (req, res) => {
  const contact = contacts.find((c) => c.id === parseInt(req.params.id));
  if (!contact) return res.status(404).json({ error: "Not found" });

  Object.assign(contact, {
    ...req.body,
    updatedAt: new Date().toISOString(),
  });

  res.json(contact);
});

app.delete("/api/contacts/:id", (req, res) => {
  const index = contacts.findIndex((c) => c.id === parseInt(req.params.id));
  if (index === -1) return res.status(404).json({ error: "Not found" });

  const deleted = contacts.splice(index, 1);
  res.json(deleted[0]);
});

app.get("/api/health", (req, res) => {
  res.json({ status: "ok" });
});

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
