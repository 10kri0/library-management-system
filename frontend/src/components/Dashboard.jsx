import React, { useState, useEffect } from 'react';
import api from '../api';
import { BookOpen, Users, Clock, AlertTriangle } from 'lucide-react';

const Dashboard = () => {
  const [stats, setStats] = useState({
    totalBooks: 0,
    issuedBooks: 0,
    lateReturns: 0,
    totalStudents: 0
  });

  useEffect(() => {
    const fetchData = async () => {
      try {
        const booksRes = await api.get('books/');
        const issuesRes = await api.get('issues/');
        
        const totalBooks = booksRes.data.reduce((acc, b) => acc + b.quantity, 0);
        const issuedBooks = issuesRes.data.filter(i => i.status === 'Issued').length;
        const lateReturns = issuesRes.data.filter(i => {
          const today = new Date();
          const dueDate = new Date(i.due_date);
          return i.status === 'Issued' && today > dueDate;
        }).length;
        
        const uniqueStudents = new Set(issuesRes.data.map(i => i.student_name)).size;

        setStats({
          totalBooks,
          issuedBooks,
          lateReturns,
          totalStudents: uniqueStudents
        });
      } catch (err) {
        console.error(err);
      }
    };
    fetchData();
  }, []);

  const statCards = [
    { label: 'Total Books', value: stats.totalBooks, icon: BookOpen, color: 'var(--primary)' },
    { label: 'Currently Issued', value: stats.issuedBooks, icon: Clock, color: 'var(--warning)' },
    { label: 'Late Returns', value: stats.lateReturns, icon: AlertTriangle, color: 'var(--danger)' },
    { label: 'Total Students', value: stats.totalStudents, icon: Users, color: 'var(--success)' },
  ];

  return (
    <div>
      <h1 style={{ marginBottom: '2rem' }}>Dashboard Overview</h1>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '1.5rem' }}>
        {statCards.map((stat, i) => (
          <div key={i} className="card" style={{ display: 'flex', alignItems: 'center', gap: '1.5rem' }}>
            <div style={{ padding: '1rem', background: `rgba(255,255,255,0.05)`, borderRadius: '1rem', color: stat.color }}>
              <stat.icon size={32} />
            </div>
            <div>
              <p style={{ color: 'var(--text-muted)', fontSize: '0.875rem' }}>{stat.label}</p>
              <h2 style={{ fontSize: '1.5rem' }}>{stat.value}</h2>
            </div>
          </div>
        ))}
      </div>
      
      <div className="card" style={{ marginTop: '2rem' }}>
        <h2>Quick Tips</h2>
        <ul style={{ marginTop: '1rem', color: 'var(--text-muted)', paddingLeft: '1.5rem' }}>
          <li>Books highlighted in red in the Records tab are past their due date.</li>
          <li>Fines are calculated automatically at ₹5 per day upon return.</li>
          <li>System is restricted to Admin users only.</li>
        </ul>
      </div>
    </div>
  );
};

export default Dashboard;
