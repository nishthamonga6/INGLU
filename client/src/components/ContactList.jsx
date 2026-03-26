import "./ContactList.css";

function ContactList({ contacts, loading, onDelete, onRefresh }) {
  if (loading) {
    return <div className="loading">Loading contacts...</div>;
  }

  if (contacts.length === 0) {
    return (
      <div className="empty-state">
        <p>No contacts yet. Create one to get started!</p>
        <button onClick={onRefresh} className="btn-refresh">
          Refresh
        </button>
      </div>
    );
  }

  return (
    <div className="contact-list">
      <div className="list-header">
        <h2>Contacts</h2>
        <button onClick={onRefresh} className="btn-refresh">
          🔄 Refresh
        </button>
      </div>

      <div className="contacts-grid">
        {contacts.map((contact) => (
          <div key={contact.id} className="contact-card">
            <div className="card-header">
              <h3>{contact.name}</h3>
              <span className="category-badge">{contact.category}</span>
            </div>

            <div className="card-body">
              <p className="contact-field">
                <b>Email:</b>{" "}
                <a href={`mailto:${contact.email}`}>{contact.email}</a>
              </p>
              <p className="contact-field">
                <b>Phone:</b>{" "}
                <a href={`tel:${contact.phone}`}>{contact.phone}</a>
              </p>
              {contact.address && (
                <p className="contact-field">
                  <b>Address:</b> {contact.address}
                </p>
              )}
              {contact.city && (
                <p className="contact-field">
                  <b>City:</b> {contact.city}
                </p>
              )}
            </div>

            <div className="card-footer">
              <button
                onClick={() => onDelete(contact.id)}
                className="btn-delete"
                title="Delete contact"
              >
                🗑️ Delete
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default ContactList;
