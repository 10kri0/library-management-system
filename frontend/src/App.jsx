import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate, Link, useLocation } from 'react-router-dom';
import { LayoutDashboard, BookOpen, ClipboardList, LogOut, Library, LockKeyhole } from 'lucide-react';
import Login from './components/Login';
import Dashboard from './components/Dashboard';
import Books from './components/Books';
import IssueBook from './components/IssueBook';
import Records from './components/Records';
import ChangePassword from './components/ChangePassword';

const ProtectedRoute = ({ children }) => {
  const token = localStorage.getItem('access');
  if (!token) return <Navigate to="/login" />;
  return children;
};

const Sidebar = () => {
  const location = useLocation();
  const handleLogout = () => {
    localStorage.clear();
    window.location.href = '/login';
  };

  const navItems = [
    { path: '/', icon: LayoutDashboard, label: 'Dashboard' },
    { path: '/books', icon: BookOpen, label: 'Books' },
    { path: '/issue', icon: Library, label: 'Issue Book' },
    { path: '/records', icon: ClipboardList, label: 'Records' },
    { path: '/change-password', icon: LockKeyhole, label: 'Change Password' },
  ];

  return (
    <div className="sidebar">
      <div className="sidebar-header">
        <Library size={32} />
        <span>LibAdmin</span>
      </div>
      <nav className="nav-links">
        {navItems.map((item) => (
          <Link
            key={item.path}
            to={item.path}
            className={`nav-link ${location.pathname === item.path ? 'active' : ''}`}
          >
            <item.icon size={20} />
            {item.label}
          </Link>
        ))}
        <button onClick={handleLogout} className="nav-link" style={{ background: 'none', border: 'none', cursor: 'pointer', width: '100%' }}>
          <LogOut size={20} />
          Logout
        </button>
      </nav>
    </div>
  );
};

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route
          path="/*"
          element={
            <ProtectedRoute>
              <div className="app-container">
                <Sidebar />
                <main className="main-content">
                  <Routes>
                    <Route path="/" element={<Dashboard />} />
                    <Route path="/books" element={<Books />} />
                    <Route path="/issue" element={<IssueBook />} />
                    <Route path="/records" element={<Records />} />
                    <Route path="/change-password" element={<ChangePassword />} />
                  </Routes>
                </main>
              </div>
            </ProtectedRoute>
          }
        />
      </Routes>
    </Router>
  );
}

export default App;
