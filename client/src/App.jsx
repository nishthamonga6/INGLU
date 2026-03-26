import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";
import ContactForm from "./components/ContactForm";
import ContactList from "./components/ContactList";

function App() {
  const [contacts, setContacts] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [tab, setTab] = useState("list");

  const API = axios.create({
    baseURL: import.meta.env.VITE_API_URL || "http://localhost:5000",
  });

  const fetchContacts = async () => {
    try {
      setLoading(true);
      const res = await API.get("/api/contacts");
      setContacts(res.data);
      setError("");
    } catch (err) {
      setError("Failed to fetch contacts");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchContacts();
  }, []);

  const addContact = async (contact) => {
    try {
      const res = await API.post("/api/contacts", contact);
      setContacts([res.data, ...contacts]);
      setTab("list");
      setError("");
    } catch (err) {
      setError(err.response?.data?.error || "Failed to add contact");
    }
  };

  const deleteContact = async (id) => {
    try {
      await API.delete(`/api/contacts/${id}`);
      setContacts(contacts.filter((c) => c.id !== id));
      setError("");
    } catch (err) {
      setError("Failed to delete contact");
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>📇 Contact Manager</h1>
        <p>Simple & Fast Contact Management</p>
      </header>

      <nav className="tabs">
        <button
          className={`tab ${tab === "list" ? "active" : ""}`}
          onClick={() => setTab("list")}
        >
          Contacts ({contacts.length})
        </button>
        <button
          className={`tab ${tab === "add" ? "active" : ""}`}
          onClick={() => setTab("add")}
        >
          Add New
        </button>
      </nav>

      {error && <div className="error">{error}</div>}

      <main className="container">
        {tab === "list" ? (
          <ContactList
            contacts={contacts}
            loading={loading}
            onDelete={deleteContact}
            onRefresh={fetchContacts}
          />
        ) : (
          <ContactForm onSubmit={addContact} />
        )}
      </main>
    </div>
  );
}

export default App;
