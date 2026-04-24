import React, { useState, useEffect } from 'react';
import api from '../api';
import { Search, Plus, Edit, Trash2 } from 'lucide-react';

const Books = () => {
  const [books, setBooks] = useState([]);
  const [search, setSearch] = useState('');
  const [showModal, setShowModal] = useState(false);
  const [currentBook, setCurrentBook] = useState({ title: '', author: '', category: '', quantity: 1, isbn: '' });

  useEffect(() => {
    fetchBooks();
  }, [search]);

  const fetchBooks = async () => {
    try {
      const res = await api.get(`books/?search=${search}`);
      setBooks(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const handleSave = async (e) => {
    e.preventDefault();
    try {
      if (currentBook.id) {
        await api.put(`books/${currentBook.id}/`, currentBook);
      } else {
        await api.post('books/', currentBook);
      }
      setShowModal(false);
      setCurrentBook({ title: '', author: '', category: '', quantity: 1, isbn: '' });
      fetchBooks();
    } catch (err) {
      console.error('Save error:', err.response?.data || err.message);
      const errorMsg = err.response?.data ? JSON.stringify(err.response.data) : 'Error saving book';
      alert(errorMsg);
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Delete this book?')) {
      await api.delete(`books/${id}/`);
      fetchBooks();
    }
  };

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h1>Book Management</h1>
        <button className="btn btn-primary" onClick={() => { setCurrentBook({ title: '', author: '', category: '', quantity: 1, isbn: '' }); setShowModal(true); }}>
          <Plus size={18} /> Add Book
        </button>
      </div>

      <div className="card" style={{ marginBottom: '2rem' }}>
        <div style={{ position: 'relative' }}>
          <Search style={{ position: 'absolute', left: '1rem', top: '50%', transform: 'translateY(-50%)', color: 'var(--text-muted)' }} size={18} />
          <input
            type="text"
            placeholder="Search by title, author, or category..."
            style={{ paddingLeft: '3rem' }}
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
        </div>
      </div>

      <div className="card">
        <table>
          <thead>
            <tr>
              <th>Title</th>
              <th>Author</th>
              <th>Category</th>
              <th>Quantity</th>
              <th>ISBN</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {books.map((book) => (
              <tr key={book.id}>
                <td>{book.title}</td>
                <td>{book.author}</td>
                <td>{book.category}</td>
                <td>{book.quantity}</td>
                <td>{book.isbn}</td>
                <td>
                  <button onClick={() => { setCurrentBook(book); setShowModal(true); }} style={{ background: 'none', border: 'none', color: 'var(--primary)', cursor: 'pointer', marginRight: '1rem' }}><Edit size={18} /></button>
                  <button onClick={() => handleDelete(book.id)} style={{ background: 'none', border: 'none', color: 'var(--danger)', cursor: 'pointer' }}><Trash2 size={18} /></button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      {showModal && (
        <div style={{ position: 'fixed', inset: 0, background: 'rgba(0,0,0,0.8)', display: 'flex', alignItems: 'center', justifyContent: 'center', zIndex: 100 }}>
          <div className="card" style={{ width: '100%', maxWidth: '500px' }}>
            <h2>{currentBook.id ? 'Edit Book' : 'Add New Book'}</h2>
            <form onSubmit={handleSave} style={{ marginTop: '1.5rem' }}>
              <div className="form-group">
                <label>Title</label>
                <input type="text" value={currentBook.title} onChange={(e) => setCurrentBook({ ...currentBook, title: e.target.value })} required />
              </div>
              <div className="form-group">
                <label>Author</label>
                <input type="text" value={currentBook.author} onChange={(e) => setCurrentBook({ ...currentBook, author: e.target.value })} required />
              </div>
              <div className="form-group">
                <label>Category</label>
                <input type="text" value={currentBook.category} onChange={(e) => setCurrentBook({ ...currentBook, category: e.target.value })} required />
              </div>
              <div style={{ display: 'flex', gap: '1rem' }}>
                <div className="form-group" style={{ flex: 1 }}>
                  <label>Quantity</label>
                  <input type="number" value={currentBook.quantity} onChange={(e) => setCurrentBook({ ...currentBook, quantity: e.target.value })} required min="0" />
                </div>
                <div className="form-group" style={{ flex: 1 }}>
                  <label>ISBN</label>
                  <input type="text" value={currentBook.isbn} onChange={(e) => setCurrentBook({ ...currentBook, isbn: e.target.value })} />
                </div>
              </div>
              <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '1rem', marginTop: '1rem' }}>
                <button type="button" className="btn" onClick={() => setShowModal(false)} style={{ background: 'var(--border)' }}>Cancel</button>
                <button type="submit" className="btn btn-primary">Save Book</button>
              </div>
            </form>
          </div>
        </div>
      )}
    </div>
  );
};

export default Books;
