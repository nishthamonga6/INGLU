"""
📇 Professional Contact Management System
Built with Streamlit + SQLite
Version: 1.0.0
"""

import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime
import os
import re
import logging
from typing import Tuple, List, Dict, Optional
from dataclasses import dataclass
from enum import Enum

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Constants
class Category(str, Enum):
    PERSONAL = "Personal"
    WORK = "Work"
    FAMILY = "Family"
    FRIENDS = "Friends"
    OTHER = "Other"

CATEGORIES = [cat.value for cat in Category]

# Validation patterns
EMAIL_PATTERN = r'^[^\s@]+@[^\s@]+\.[^\s@]+$'
PHONE_PATTERN = r'^[0-9\-\+\s\(\)]+$'

# Set page configuration
st.set_page_config(
    page_title="Contact Management Pro",
    page_icon="📇",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com',
        'Report a bug': 'https://github.com',
        'About': 'Professional Contact Management System v1.0'
    }
)

# Professional CSS
st.markdown("""
    <style>
    :root {
        --primary: #667eea;
        --secondary: #764ba2;
        --success: #27ae60;
        --danger: #e74c3c;
        --warning: #f39c12;
        --light: #f8f9fa;
        --dark: #2c3e50;
    }
    
    .main {
        padding: 2rem;
        background: #f5f7fa;
    }
    
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 12px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);
    }
    
    .header-container h1 {
        font-size: 2.5rem;
        margin: 0;
        font-weight: 700;
    }
    
    .header-container p {
        margin: 0.5rem 0 0 0;
        opacity: 0.9;
        font-size: 1.1rem;
    }
    
    .contact-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #667eea;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        transition: all 0.3s ease;
    }
    
    .contact-card:hover {
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
        transform: translateY(-2px);
    }
    
    .contact-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid #e0e0e0;
    }
    
    .contact-name {
        font-size: 1.3rem;
        font-weight: 600;
        color: #2c3e50;
        margin: 0;
    }
    
    .category-badge {
        display: inline-block;
        padding: 0.35rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        background: #e3f2fd;
        color: #1976d2;
    }
    
    .contact-detail {
        margin: 0.75rem 0;
        color: #555;
        font-size: 0.95rem;
    }
    
    .contact-detail-label {
        font-weight: 600;
        color: #333;
        margin-right: 0.5rem;
    }
    
    .contact-detail-value {
        color: #666;
    }
    
    .stats-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin-bottom: 2rem;
    }
    
    .stat-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
    }
    
    .stat-number {
        font-size: 2rem;
        font-weight: 700;
        color: #667eea;
        margin: 0;
    }
    
    .stat-label {
        color: #666;
        font-size: 0.9rem;
        margin: 0.5rem 0 0 0;
    }
    
    .form-section {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        margin-bottom: 2rem;
    }
    
    .form-section h2 {
        color: #2c3e50;
        font-size: 1.5rem;
        margin-bottom: 1.5rem;
        padding-bottom: 1rem;
        border-bottom: 2px solid #667eea;
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 0.75rem 1.5rem;
        border: none;
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        opacity: 0.9;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    }
    
    .success-message {
        background: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    
    .error-message {
        background: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
    }
    
    .footer {
        text-align: center;
        padding: 2rem;
        color: #999;
        font-size: 0.9rem;
        margin-top: 3rem;
        border-top: 1px solid #e0e0e0;
    }
    </style>
""", unsafe_allow_html=True)

# ===================== DATABASE LAYER =====================

class DatabaseManager:
    """Professional database management with proper error handling"""
    
    DB_FILE = "contacts.db"
    
    @staticmethod
    def init_db() -> None:
        """Initialize database with proper schema"""
        try:
            if not os.path.exists(DatabaseManager.DB_FILE):
                conn = sqlite3.connect(DatabaseManager.DB_FILE)
                c = conn.cursor()
                
                c.execute('''
                    CREATE TABLE contacts (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT NOT NULL,
                        email TEXT NOT NULL,
                        phone TEXT NOT NULL,
                        address TEXT DEFAULT '',
                        city TEXT DEFAULT '',
                        category TEXT DEFAULT 'Personal',
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                
                c.execute('CREATE INDEX idx_email ON contacts(email)')
                c.execute('CREATE INDEX idx_phone ON contacts(phone)')
                c.execute('CREATE INDEX idx_category ON contacts(category)')
                c.execute('CREATE INDEX idx_created_at ON contacts(created_at)')
                
                conn.commit()
                conn.close()
                logger.info("Database initialized successfully")
        except Exception as e:
            logger.error(f"Database initialization error: {str(e)}")
            raise
    
    @staticmethod
    def get_connection() -> sqlite3.Connection:
        """Get database connection with proper configuration"""
        try:
            conn = sqlite3.connect(DatabaseManager.DB_FILE)
            conn.row_factory = sqlite3.Row
            return conn
        except sqlite3.Error as e:
            logger.error(f"Database connection error: {str(e)}")
            raise

# ===================== VALIDATION LAYER =====================

class ContactValidator:
    """Professional validation with comprehensive error checking"""
    
    @staticmethod
    def validate_name(name: str) -> Tuple[bool, str]:
        """Validate contact name"""
        if not name or not name.strip():
            return False, "Name is required"
        
        name = name.strip()
        if len(name) > 100:
            return False, "Name cannot exceed 100 characters"
        
        if len(name) < 2:
            return False, "Name must be at least 2 characters"
        
        return True, ""
    
    @staticmethod
    def validate_email(email: str) -> Tuple[bool, str]:
        """Validate email with RFC standards"""
        if not email or not email.strip():
            return False, "Email is required"
        
        email = email.strip().lower()
        if not re.match(EMAIL_PATTERN, email):
            return False, "Invalid email format (e.g., user@example.com)"
        
        if len(email) > 255:
            return False, "Email cannot exceed 255 characters"
        
        return True, ""
    
    @staticmethod
    def validate_phone(phone: str) -> Tuple[bool, str]:
        """Validate phone number"""
        if not phone or not phone.strip():
            return False, "Phone is required"
        
        phone = phone.strip()
        if not re.match(PHONE_PATTERN, phone):
            return False, "Invalid phone format (numbers, spaces, dashes, +, parentheses only)"
        
        if len(phone) > 20:
            return False, "Phone cannot exceed 20 characters"
        
        if len(phone) < 7:
            return False, "Phone must be at least 7 characters"
        
        return True, ""
    
    @staticmethod
    def validate_address(address: str) -> Tuple[bool, str]:
        """Validate address"""
        if address and len(address) > 255:
            return False, "Address cannot exceed 255 characters"
        return True, ""
    
    @staticmethod
    def validate_city(city: str) -> Tuple[bool, str]:
        """Validate city"""
        if city and len(city) > 50:
            return False, "City cannot exceed 50 characters"
        return True, ""
    
    @staticmethod
    def validate_all(name: str, email: str, phone: str, address: str, city: str) -> Tuple[bool, List[str]]:
        """Validate all fields"""
        errors = []
        
        valid, msg = ContactValidator.validate_name(name)
        if not valid:
            errors.append(msg)
        
        valid, msg = ContactValidator.validate_email(email)
        if not valid:
            errors.append(msg)
        
        valid, msg = ContactValidator.validate_phone(phone)
        if not valid:
            errors.append(msg)
        
        valid, msg = ContactValidator.validate_address(address)
        if not valid:
            errors.append(msg)
        
        valid, msg = ContactValidator.validate_city(city)
        if not valid:
            errors.append(msg)
        
        return len(errors) == 0, errors

# ===================== CONTACT OPERATIONS =====================

class ContactManager:
    """Professional contact management operations"""
    
    @staticmethod
    def add_contact(name: str, email: str, phone: str, address: str, city: str, category: str) -> Tuple[bool, str]:
        """Add new contact with error handling"""
        try:
            conn = DatabaseManager.get_connection()
            c = conn.cursor()
            
            c.execute('''
                INSERT INTO contacts (name, email, phone, address, city, category)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (name.strip(), email.strip(), phone.strip(), address.strip(), city.strip(), category))
            
            conn.commit()
            conn.close()
            
            logger.info(f"Contact added: {name}")
            return True, "✅ Contact added successfully!"
        except sqlite3.IntegrityError:
            return False, f"❌ A contact with this email already exists"
        except Exception as e:
            logger.error(f"Add contact error: {str(e)}")
            return False, f"❌ Error: {str(e)}"
    
    @staticmethod
    def get_all_contacts() -> List[sqlite3.Row]:
        """Get all contacts sorted by creation date"""
        try:
            conn = DatabaseManager.get_connection()
            c = conn.cursor()
            c.execute('SELECT * FROM contacts ORDER BY created_at DESC')
            contacts = c.fetchall()
            conn.close()
            return contacts
        except Exception as e:
            logger.error(f"Get contacts error: {str(e)}")
            return []
    
    @staticmethod
    def search_contacts(query: str) -> List[sqlite3.Row]:
        """Search contacts with case-insensitive matching"""
        try:
            conn = DatabaseManager.get_connection()
            c = conn.cursor()
            query = f'%{query.strip()}%'
            c.execute('''
                SELECT * FROM contacts 
                WHERE LOWER(name) LIKE LOWER(?) 
                   OR LOWER(email) LIKE LOWER(?)
                   OR phone LIKE ?
                ORDER BY created_at DESC
            ''', (query, query, query))
            contacts = c.fetchall()
            conn.close()
            return contacts
        except Exception as e:
            logger.error(f"Search error: {str(e)}")
            return []
    
    @staticmethod
    def get_contact(contact_id: int) -> Optional[sqlite3.Row]:
        """Get single contact by ID"""
        try:
            conn = DatabaseManager.get_connection()
            c = conn.cursor()
            c.execute('SELECT * FROM contacts WHERE id = ?', (contact_id,))
            contact = c.fetchone()
            conn.close()
            return contact
        except Exception as e:
            logger.error(f"Get contact error: {str(e)}")
            return None
    
    @staticmethod
    def update_contact(contact_id: int, name: str, email: str, phone: str, address: str, city: str, category: str) -> Tuple[bool, str]:
        """Update existing contact"""
        try:
            conn = DatabaseManager.get_connection()
            c = conn.cursor()
            c.execute('''
                UPDATE contacts 
                SET name = ?, email = ?, phone = ?, address = ?, city = ?, category = ?, 
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (name.strip(), email.strip(), phone.strip(), address.strip(), city.strip(), category, contact_id))
            
            if c.rowcount == 0:
                conn.close()
                return False, "❌ Contact not found"
            
            conn.commit()
            conn.close()
            
            logger.info(f"Contact updated: {name}")
            return True, "✅ Contact updated successfully!"
        except Exception as e:
            logger.error(f"Update contact error: {str(e)}")
            return False, f"❌ Error: {str(e)}"
    
    @staticmethod
    def delete_contact(contact_id: int) -> Tuple[bool, str]:
        """Delete contact with confirmation"""
        try:
            conn = DatabaseManager.get_connection()
            c = conn.cursor()
            
            # Get contact name for logging
            c.execute('SELECT name FROM contacts WHERE id = ?', (contact_id,))
            result = c.fetchone()
            
            if not result:
                conn.close()
                return False, "❌ Contact not found"
            
            name = result[0]
            
            # Delete contact
            c.execute('DELETE FROM contacts WHERE id = ?', (contact_id,))
            conn.commit()
            conn.close()
            
            logger.info(f"Contact deleted: {name}")
            return True, "✅ Contact deleted successfully!"
        except Exception as e:
            logger.error(f"Delete contact error: {str(e)}")
            return False, f"❌ Error: {str(e)}"
    
    @staticmethod
    def get_statistics() -> Dict:
        """Get contact statistics"""
        try:
            conn = DatabaseManager.get_connection()
            c = conn.cursor()
            
            c.execute('SELECT COUNT(*) FROM contacts')
            total = c.fetchone()[0]
            
            c.execute('SELECT category, COUNT(*) FROM contacts GROUP BY category')
            categories = dict(c.fetchall())
            
            conn.close()
            
            return {
                'total': total,
                'by_category': categories
            }
        except Exception as e:
            logger.error(f"Statistics error: {str(e)}")
            return {'total': 0, 'by_category': {}}

# ===================== UI COMPONENTS =====================

# Page header
st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                padding: 2rem; border-radius: 10px; margin-bottom: 2rem; color: white; text-align: center;'>
        <h1 style='margin: 0; font-size: 2.5rem;'>📇 Contact Management</h1>
        <p style='margin: 0.5rem 0 0 0; opacity: 0.9;'>Manage your contacts efficiently</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("📋 Menu")
tab = st.sidebar.radio("Select Option", ["➕ Add Contact", "👁️ View Contacts", "🔍 Search"])

# Main content based on tab
if tab == "➕ Add Contact":
    st.header("Add New Contact")
    
    with st.form("add_contact_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("👤 Name *", max_chars=100, placeholder="Enter full name")
            email = st.text_input("📧 Email *", placeholder="Enter email")
            phone = st.text_input("📱 Phone *", placeholder="Enter phone")
        
        with col2:
            address = st.text_input("📍 Address", max_chars=255, placeholder="Optional")
            city = st.text_input("🏢 City", max_chars=50, placeholder="Optional")
            category = st.selectbox("🏷️ Category", CATEGORIES)
        
        submit = st.form_submit_button("✅ Save Contact", use_container_width=True)
    
    if submit:
        valid, errors = ContactValidator.validate_all(name, email, phone, address, city)
        
        if not valid:
            for error in errors:
                st.error(f"❌ {error}")
        else:
            success, msg = ContactManager.add_contact(name, email, phone, address, city, category)
            if success:
                st.success(msg)
                st.balloons()
            else:
                st.error(msg)

elif tab == "➕ Add Contact":
    st.header("Add New Contact")
    
    with st.form("add_contact_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("👤 Name *", max_chars=100, placeholder="Enter full name")
            email = st.text_input("📧 Email *", placeholder="Enter email")
            phone = st.text_input("📱 Phone *", placeholder="Enter phone")
        
        with col2:
            address = st.text_input("📍 Address", max_chars=255, placeholder="Optional")
            city = st.text_input("🏢 City", max_chars=50, placeholder="Optional")
            category = st.selectbox("🏷️ Category", CATEGORIES)
        
        submit = st.form_submit_button("✅ Save Contact", use_container_width=True)
    
    if submit:
        valid, errors = ContactValidator.validate_all(name, email, phone, address, city)
        
        if not valid:
            for error in errors:
                st.error(f"❌ {error}")
        else:
            success, msg = ContactManager.add_contact(name, email, phone, address, city, category)
            if success:
                st.success(msg)
                st.balloons()
            else:
                st.error(msg)

elif tab == "👁️ View Contacts":
    st.header("All Contacts")
    
    contacts = ContactManager.get_all_contacts()
    
    if not contacts:
        st.info("📭 No contacts yet. Add one to get started!")
    else:
        st.success(f"✅ Total: {len(contacts)} contacts")
        
        # Filter by category
        categories = list(set([c['category'] for c in contacts]))
        selected_cat = st.selectbox("Filter by category:", ["All"] + categories)
        
        if selected_cat != "All":
            contacts = [c for c in contacts if c['category'] == selected_cat]
        
        for contact in contacts:
            col1, col2 = st.columns([4, 1])
            
            with col1:
                st.markdown(f"""
                    <div style='background: white; padding: 1.5rem; border-radius: 10px; border-left: 4px solid #667eea; margin-bottom: 1rem; box-shadow: 0 2px 8px rgba(0,0,0,0.08);'>
                        <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; padding-bottom: 1rem; border-bottom: 1px solid #e0e0e0;'>
                            <h4 style='margin: 0; color: #2c3e50; font-size: 1.2rem;'>{contact['name']}</h4>
                            <span style='background: #e3f2fd; color: #1976d2; padding: 0.35rem 0.75rem; border-radius: 20px; font-size: 0.75rem; font-weight: 600;'>{contact['category']}</span>
                        </div>
                        <p style='margin: 0.75rem 0; color: #555;'><b style='color: #333;'>📧</b> <a href="mailto:{contact['email']}">{contact['email']}</a></p>
                        <p style='margin: 0.75rem 0; color: #555;'><b style='color: #333;'>📱</b> <a href="tel:{contact['phone']}">{contact['phone']}</a></p>
                        {f"<p style='margin: 0.75rem 0; color: #555;'><b style='color: #333;'>📍</b> {contact['address']}</p>" if contact['address'] else ""}
                        {f"<p style='margin: 0.75rem 0; color: #555;'><b style='color: #333;'>🏢</b> {contact['city']}</p>" if contact['city'] else ""}
                        <p style='margin-top: 1rem; font-size: 0.85rem; color: #999; border-top: 1px solid #e0e0e0; padding-top: 1rem;'>📅 {contact['created_at'][:10]}</p>
                    </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.write("")
                if st.button("🗑️", key=f"delete_{contact['id']}", use_container_width=True):
                    success, msg = ContactManager.delete_contact(contact['id'])
                    if success:
                        st.success(msg)
                        st.rerun()

elif tab == "🔍 Search":
    st.header("Search Contacts")
    
    search_query = st.text_input("🔍 Search by name, email, or phone:", placeholder="Type to search...")
    
    if search_query:
        contacts = ContactManager.search_contacts(search_query)
        
        if not contacts:
            st.warning(f"❌ No contacts found for '{search_query}'")
        else:
            st.success(f"✅ Found {len(contacts)} contact(s)")
            
            for contact in contacts:
                col1, col2 = st.columns([4, 1])
                
                with col1:
                    st.markdown(f"""
                        <div style='background: white; padding: 1.5rem; border-radius: 10px; border-left: 4px solid #667eea; margin-bottom: 1rem; box-shadow: 0 2px 8px rgba(0,0,0,0.08);'>
                            <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; padding-bottom: 1rem; border-bottom: 1px solid #e0e0e0;'>
                                <h4 style='margin: 0; color: #2c3e50; font-size: 1.2rem;'>{contact['name']}</h4>
                                <span style='background: #e3f2fd; color: #1976d2; padding: 0.35rem 0.75rem; border-radius: 20px; font-size: 0.75rem; font-weight: 600;'>{contact['category']}</span>
                            </div>
                            <p style='margin: 0.75rem 0; color: #555;'><b style='color: #333;'>📧</b> <a href="mailto:{contact['email']}">{contact['email']}</a></p>
                            <p style='margin: 0.75rem 0; color: #555;'><b style='color: #333;'>📱</b> <a href="tel:{contact['phone']}">{contact['phone']}</a></p>
                            {f"<p style='margin: 0.75rem 0; color: #555;'><b style='color: #333;'>📍</b> {contact['address']}</p>" if contact['address'] else ""}
                            {f"<p style='margin: 0.75rem 0; color: #555;'><b style='color: #333;'>🏢</b> {contact['city']}</p>" if contact['city'] else ""}
                            <p style='margin-top: 1rem; font-size: 0.85rem; color: #999; border-top: 1px solid #e0e0e0; padding-top: 1rem;'>📅 {contact['created_at'][:10]}</p>
                        </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    st.write("")
                    if st.button("🗑️", key=f"del_{contact['id']}", use_container_width=True):
                        success, msg = ContactManager.delete_contact(contact['id'])
                        if success:
                            st.success(msg)
                            st.rerun()
    else:
        st.info("💡 Enter a search term to find contacts by name, email, or phone")

# Initialize database on startup
if __name__ == "__main__":
    DatabaseManager.init_db()

# Footer
st.markdown("---")
st.markdown("""
    <div class="footer">
        <p>📇 <b>Contact Management Pro</b> | Professional • Reliable • Fast | v1.0 | 2026</p>
    </div>
""", unsafe_allow_html=True)
