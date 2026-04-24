import React, { useState, useEffect } from 'react';
import api from '../api';
import { Filter } from 'lucide-react';

const Records = () => {
  const [records, setRecords] = useState([]);
  const [statusFilter, setStatusFilter] = useState('');
  const [dueDateDrafts, setDueDateDrafts] = useState({});

  useEffect(() => {
    fetchRecords();
  }, [statusFilter]);

  const fetchRecords = async () => {
    try {
      const res = await api.get(`issues/?status=${statusFilter}`);
      setRecords(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  const handleReturn = async (id) => {
    try {
      await api.post(`issues/${id}/return_book/`);
      fetchRecords();
    } catch (err) {
      alert('Error returning book');
    }
  };

  const addDays = (dateString, days) => {
    const nextDate = new Date(dateString);
    nextDate.setDate(nextDate.getDate() + days);
    return nextDate.toISOString().split('T')[0];
  };

  const handleExtendDueDate = async (record) => {
    const dueDate = dueDateDrafts[record.id] || addDays(record.due_date, 7);

    try {
      await api.post(`issues/${record.id}/extend_due_date/`, { due_date: dueDate });
      fetchRecords();
      alert('Due date extended successfully');
    } catch (err) {
      alert(err.response?.data?.error || 'Error extending due date');
    }
  };

  const isLate = (record) => {
    const today = new Date();
    const dueDate = new Date(record.due_date);
    if (record.status === 'Issued' && today > dueDate) return true;
    if (record.status === 'Returned' && new Date(record.return_date) > dueDate) return true;
    return false;
  };

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h1>Issue History & Records</h1>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <Filter size={18} color="var(--text-muted)" />
          <select 
            value={statusFilter} 
            onChange={(e) => setStatusFilter(e.target.value)}
            style={{ width: 'auto', background: 'var(--card-bg)' }}
          >
            <option value="">All Status</option>
            <option value="Issued">Issued</option>
            <option value="Returned">Returned</option>
          </select>
        </div>
      </div>

      <div className="card">
        <table>
          <thead>
            <tr>
              <th>Student</th>
              <th>Book</th>
              <th>Issue Date</th>
              <th>Due Date</th>
              <th>Return Date</th>
              <th>Fine</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {records.map((record) => (
              <tr key={record.id} className={isLate(record) ? 'late-row' : ''}>
                <td>{record.student_name}</td>
                <td>{record.book_title}</td>
                <td>{record.issue_date}</td>
                <td>{record.due_date}</td>
                <td>{record.return_date || '-'}</td>
                <td>₹{record.fine}</td>
                <td>
                  <span style={{ 
                    padding: '0.25rem 0.5rem', 
                    borderRadius: '0.25rem', 
                    fontSize: '0.75rem',
                    background: record.status === 'Returned' ? 'rgba(34, 197, 94, 0.2)' : 'rgba(245, 158, 11, 0.2)',
                    color: record.status === 'Returned' ? 'var(--success)' : 'var(--warning)'
                  }}>
                    {record.status}
                  </span>
                </td>
                <td>
                  {record.status === 'Issued' && (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem', minWidth: '180px' }}>
                      <input
                        type="date"
                        value={dueDateDrafts[record.id] || record.due_date}
                        onChange={(e) => setDueDateDrafts({ ...dueDateDrafts, [record.id]: e.target.value })}
                        style={{ padding: '0.35rem 0.5rem' }}
                        min={record.due_date}
                      />
                      <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                        <button onClick={() => handleReturn(record.id)} className="btn btn-primary" style={{ padding: '0.25rem 0.75rem', fontSize: '0.75rem' }}>
                          Mark Returned
                        </button>
                        <button onClick={() => handleExtendDueDate(record)} className="btn" style={{ padding: '0.25rem 0.75rem', fontSize: '0.75rem' }}>
                          Extend
                        </button>
                      </div>
                    </div>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Records;
