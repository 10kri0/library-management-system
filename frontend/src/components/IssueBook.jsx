import React, { useState, useEffect } from 'react';
import api from '../api';
import { useNavigate } from 'react-router-dom';

const IssueBook = () => {
  const [books, setBooks] = useState([]);
  const [formData, setFormData] = useState({
    student_name: '',
    book: '',
    due_date: ''
  });
  const navigate = useNavigate();

  useEffect(() => {
    api.get('books/').then(res => setBooks(res.data.filter(b => b.quantity > 0)));
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!formData.book) {
      alert('Please select a book');
      return;
    }
    try {
      console.log('Issuing book with data:', formData);
      await api.post('issues/', formData);
      navigate('/records');
    } catch (err) {
      console.error('Issue error:', err.response?.data || err.message);
      const errorMsg = err.response?.data?.error || 
                       err.response?.data?.detail || 
                       JSON.stringify(err.response?.data) || 
                       'Error issuing book';
      alert(errorMsg);
    }
  };

  return (
    <div style={{ maxWidth: '600px', margin: '0 auto' }}>
      <h1>Issue a Book</h1>
      <div className="card" style={{ marginTop: '2rem' }}>
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Student Name</label>
            <input 
              type="text" 
              value={formData.student_name} 
              onChange={(e) => setFormData({...formData, student_name: e.target.value})} 
              required 
            />
          </div>
          <div className="form-group">
            <label>Book</label>
            <select 
              value={formData.book} 
              onChange={(e) => setFormData({...formData, book: e.target.value})} 
              required
            >
              <option value="">Select a book</option>
              {books.map(book => (
                <option key={book.id} value={book.id}>{book.title} ({book.quantity} available)</option>
              ))}
            </select>
          </div>
          <div className="form-group">
            <label>Due Date</label>
            <input 
              type="date" 
              value={formData.due_date} 
              onChange={(e) => setFormData({...formData, due_date: e.target.value})} 
              required 
              min={new Date().toISOString().split('T')[0]}
            />
          </div>
          <button type="submit" className="btn btn-primary" style={{ width: '100%', marginTop: '1rem' }}>
            Issue Book
          </button>
        </form>
      </div>
    </div>
  );
};

export default IssueBook;
