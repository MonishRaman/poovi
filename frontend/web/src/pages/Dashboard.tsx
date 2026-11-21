import { useState, useEffect } from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import ChatView from '../components/dashboard/ChatView';
import KnowledgeView from '../components/dashboard/KnowledgeView';
import GoalsView from '../components/dashboard/GoalsView';
import MemoryView from '../components/dashboard/MemoryView';
import BrainView from '../components/dashboard/BrainView';
import SettingsView from '../components/dashboard/SettingsView';

type TabType = 'chat' | 'knowledge' | 'goals' | 'memory' | 'brain' | 'settings';

export default function Dashboard() {
  const { user, loading, logout } = useAuth();
  const [activeTab, setActiveTab] = useState<TabType>('chat');
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [isMobile, setIsMobile] = useState(false);

  useEffect(() => {
    const handleResize = () => {
      setIsMobile(window.innerWidth < 768);
    };
    handleResize();
    window.addEventListener('resize', handleResize);
    return () => window.removeEventListener('resize', handleResize);
  }, []);

  if (loading) {
    return (
      <div style={styles.loadingContainer}>
        <div style={styles.spinner} />
        <span style={styles.loadingText}>Initializing Poovi AI Operating System...</span>
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  const navItems = [
    { id: 'chat' as TabType, label: 'AI Assistant', icon: '💬', desc: 'RAG & Context Chat' },
    { id: 'knowledge' as TabType, label: 'Knowledge Base', icon: '📚', desc: 'Vector Chunks & Documents' },
    { id: 'goals' as TabType, label: 'Goals & Planner', icon: '🎯', desc: 'Milestones & Tasks' },
    { id: 'memory' as TabType, label: 'Memory Engine', icon: '🧠', desc: 'Persistent Knowledge' },
    { id: 'brain' as TabType, label: 'Cognitive Brain', icon: '⚡', desc: 'Mental Profile' },
    { id: 'settings' as TabType, label: 'Settings & Privacy', icon: '⚙️', desc: 'GDPR & Account' },
  ];

  const handleTabClick = (id: TabType) => {
    setActiveTab(id);
    if (isMobile) {
      setSidebarOpen(false);
    }
  };

  return (
    <div style={styles.layout}>
      {/* Mobile Top Header */}
      {isMobile && (
        <header style={styles.mobileHeader}>
          <div style={styles.brand}>
            <span style={styles.brandEmoji}>🌸</span>
            <span style={styles.brandName}>Poovi OS</span>
          </div>
          <button
            style={styles.hamburgerBtn}
            onClick={() => setSidebarOpen(!sidebarOpen)}
            aria-label="Toggle Navigation"
          >
            {sidebarOpen ? '✕' : '☰'}
          </button>
        </header>
      )}

      {/* Main Left Navigation Bar */}
      <aside
        style={{
          ...styles.navBar,
          ...(isMobile
            ? {
                position: 'fixed',
                top: '56px',
                bottom: 0,
                left: sidebarOpen ? 0 : '-280px',
                zIndex: 1000,
                width: '280px',
                transition: 'left 0.25s ease-in-out',
                boxShadow: sidebarOpen ? '4px 0 24px rgba(0,0,0,0.6)' : 'none',
              }
            : {}),
        }}
      >
        <div style={styles.navTop}>
          {!isMobile && (
            <div style={styles.brand}>
              <span style={styles.brandEmoji}>🌸</span>
              <div style={styles.brandTextWrap}>
                <span style={styles.brandName}>Poovi</span>
                <span style={styles.versionBadge}>OS v1.0</span>
              </div>
            </div>
          )}

          <nav style={styles.navList}>
            {navItems.map((item) => {
              const isActive = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  onClick={() => handleTabClick(item.id)}
                  style={{
                    ...styles.navBtn,
                    ...(isActive ? styles.navBtnActive : {}),
                  }}
                >
                  <span style={styles.navIcon}>{item.icon}</span>
                  <div style={styles.navBtnText}>
                    <span style={styles.navLabel}>{item.label}</span>
                    <span style={styles.navDesc}>{item.desc}</span>
                  </div>
                </button>
              );
            })}
          </nav>
        </div>

        {/* User profile & logout footer */}
        <div style={styles.navBottom}>
          <div style={styles.userProfile}>
            <div style={styles.avatar}>
              {user.name.slice(0, 1).toUpperCase()}
            </div>
            <div style={styles.userInfo}>
              <span style={styles.userName}>{user.name}</span>
              <span style={styles.userEmail}>{user.email}</span>
            </div>
          </div>
          <button style={styles.logoutBtn} onClick={logout} title="Sign Out">
            ⎋
          </button>
        </div>
      </aside>

      {/* Mobile Backdrop */}
      {isMobile && sidebarOpen && (
        <div
          style={styles.mobileBackdrop}
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Dynamic Content Panel */}
      <main
        style={{
          ...styles.contentPane,
          ...(isMobile ? { marginTop: '56px' } : {}),
        }}
      >
        {activeTab === 'chat' && <ChatView />}
        {activeTab === 'knowledge' && <KnowledgeView />}
        {activeTab === 'goals' && <GoalsView />}
        {activeTab === 'memory' && <MemoryView />}
        {activeTab === 'brain' && <BrainView />}
        {activeTab === 'settings' && <SettingsView />}
      </main>
    </div>
  );
}

const styles: Record<string, React.CSSProperties> = {
  loadingContainer: {
    minHeight: '100vh',
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: '#0a0d14',
    gap: '16px',
  },
  spinner: {
    width: '36px',
    height: '36px',
    border: '3px solid rgba(139, 92, 246, 0.2)',
    borderTopColor: '#8b5cf6',
    borderRadius: '50%',
    animation: 'spin 0.8s linear infinite',
  },
  loadingText: {
    color: '#94a3b8',
    fontSize: '14px',
  },
  layout: {
    display: 'flex',
    height: '100vh',
    width: '100vw',
    overflow: 'hidden',
    backgroundColor: '#0a0d14',
    position: 'relative',
  },
  mobileHeader: {
    position: 'fixed',
    top: 0,
    left: 0,
    right: 0,
    height: '56px',
    backgroundColor: '#0c101a',
    borderBottom: '1px solid rgba(255, 255, 255, 0.08)',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'space-between',
    padding: '0 16px',
    zIndex: 1001,
  },
  hamburgerBtn: {
    backgroundColor: 'transparent',
    border: 'none',
    color: '#f8fafc',
    fontSize: '22px',
    cursor: 'pointer',
    padding: '8px',
  },
  mobileBackdrop: {
    position: 'fixed',
    top: '56px',
    left: 0,
    right: 0,
    bottom: 0,
    backgroundColor: 'rgba(0, 0, 0, 0.65)',
    zIndex: 999,
  },
  navBar: {
    width: '260px',
    backgroundColor: '#0c101a',
    borderRight: '1px solid rgba(255, 255, 255, 0.08)',
    display: 'flex',
    flexDirection: 'column',
    justifyContent: 'space-between',
    flexShrink: 0,
    height: '100%',
  },
  navTop: {
    display: 'flex',
    flexDirection: 'column',
  },
  brand: {
    display: 'flex',
    alignItems: 'center',
    gap: '12px',
    padding: '20px',
    borderBottom: '1px solid rgba(255, 255, 255, 0.06)',
  },
  brandEmoji: {
    fontSize: '28px',
  },
  brandTextWrap: {
    display: 'flex',
    alignItems: 'center',
    gap: '8px',
  },
  brandName: {
    fontSize: '18px',
    fontWeight: '700',
    color: '#f9fafb',
    letterSpacing: '-0.3px',
  },
  versionBadge: {
    fontSize: '10px',
    fontWeight: '600',
    backgroundColor: 'rgba(139, 92, 246, 0.15)',
    color: '#c084fc',
    padding: '2px 6px',
    borderRadius: '4px',
  },
  navList: {
    padding: '16px 12px',
    display: 'flex',
    flexDirection: 'column',
    gap: '6px',
  },
  navBtn: {
    display: 'flex',
    alignItems: 'center',
    gap: '12px',
    padding: '12px 14px',
    borderRadius: '10px',
    backgroundColor: 'transparent',
    border: 'none',
    color: '#94a3b8',
    cursor: 'pointer',
    textAlign: 'left',
    transition: 'all 0.15s ease',
  },
  navBtnActive: {
    backgroundColor: 'rgba(139, 92, 246, 0.12)',
    color: '#ffffff',
    boxShadow: '0 1px 4px rgba(139, 92, 246, 0.1)',
  },
  navIcon: {
    fontSize: '18px',
  },
  navBtnText: {
    display: 'flex',
    flexDirection: 'column',
  },
  navLabel: {
    fontSize: '13px',
    fontWeight: '600',
  },
  navDesc: {
    fontSize: '11px',
    color: '#64748b',
    marginTop: '2px',
  },
  navBottom: {
    padding: '16px',
    borderTop: '1px solid rgba(255, 255, 255, 0.06)',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'space-between',
  },
  userProfile: {
    display: 'flex',
    alignItems: 'center',
    gap: '10px',
    overflow: 'hidden',
  },
  avatar: {
    width: '32px',
    height: '32px',
    borderRadius: '50%',
    backgroundColor: '#8b5cf6',
    color: '#ffffff',
    display: 'flex',
    alignItems: 'center',
    justifyContent: 'center',
    fontWeight: '700',
    fontSize: '13px',
    flexShrink: 0,
  },
  userInfo: {
    display: 'flex',
    flexDirection: 'column',
    overflow: 'hidden',
  },
  userName: {
    fontSize: '13px',
    fontWeight: '600',
    color: '#f9fafb',
    whiteSpace: 'nowrap',
    overflow: 'hidden',
    textOverflow: 'ellipsis',
  },
  userEmail: {
    fontSize: '11px',
    color: '#64748b',
    whiteSpace: 'nowrap',
    overflow: 'hidden',
    textOverflow: 'ellipsis',
  },
  logoutBtn: {
    background: 'none',
    border: 'none',
    color: '#94a3b8',
    fontSize: '18px',
    cursor: 'pointer',
    padding: '4px',
    borderRadius: '4px',
  },
  contentPane: {
    flex: 1,
    height: '100%',
    overflow: 'hidden',
    display: 'flex',
  },
};
