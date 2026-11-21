import { useState, useEffect } from 'react';
import { brainApi, type BrainSnapshot } from '../../services/api';

export default function BrainView() {
  const [brain, setBrain] = useState<BrainSnapshot | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadBrain();
  }, []);

  const loadBrain = async () => {
    try {
      setLoading(true);
      const snapshot = await brainApi.get();
      setBrain(snapshot);
    } catch (err) {
      console.error('Failed to load brain snapshot:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <div>
          <h1 style={styles.title}>User Brain & Cognitive Profile</h1>
          <p style={styles.subtitle}>
            Poovi's real-time mental model of who you are, how you think, your communication
            preferences, and active ambitions.
          </p>
        </div>
        <button style={styles.refreshBtn} onClick={loadBrain}>
          🔄 Refresh Mental Model
        </button>
      </div>

      {loading ? (
        <div style={styles.emptyState}>Analyzing cognitive snapshot...</div>
      ) : !brain ? (
        <div style={styles.emptyState}>No cognitive snapshot generated yet. Chat with Poovi to form your profile!</div>
      ) : (
        <div style={styles.grid}>
          {/* Identity Card */}
          <div style={styles.card}>
            <div style={styles.cardHeader}>
              <span style={styles.cardIcon}>👤</span>
              <h3 style={styles.cardTitle}>Identity & Role</h3>
            </div>
            <div style={styles.infoRow}>
              <span style={styles.infoLabel}>Role:</span>
              <span style={styles.infoValue}>{brain.user_identity?.role || 'Software Engineer / Builder'}</span>
            </div>
            <div style={styles.infoRow}>
              <span style={styles.infoLabel}>Technical Level:</span>
              <span style={styles.infoValue}>{brain.user_identity?.technical_level || 'Advanced'}</span>
            </div>
            <div style={styles.infoRow}>
              <span style={styles.infoLabel}>Domain Interests:</span>
              <div style={styles.tagWrap}>
                {(brain.user_identity?.domain_interests || ['Artificial Intelligence', 'Operating Systems', 'System Design']).map((tag, i) => (
                  <span key={i} style={styles.interestTag}>{tag}</span>
                ))}
              </div>
            </div>
          </div>

          {/* Current Focus Card */}
          <div style={styles.card}>
            <div style={styles.cardHeader}>
              <span style={styles.cardIcon}>🎯</span>
              <h3 style={styles.cardTitle}>Current Focus</h3>
            </div>
            <p style={styles.highlightText}>
              {brain.current_focus || 'Building and mastering AI Operating Systems and Deep Engineering Systems'}
            </p>
          </div>

          {/* Learning Style Card */}
          <div style={styles.card}>
            <div style={styles.cardHeader}>
              <span style={styles.cardIcon}>📖</span>
              <h3 style={styles.cardTitle}>Learning Style</h3>
            </div>
            <p style={styles.cardText}>
              {brain.learning_style || 'Hands-on, first-principles exploration, architecture-first decomposition with clear code examples.'}
            </p>
          </div>

          {/* Communication Preference Card */}
          <div style={styles.card}>
            <div style={styles.cardHeader}>
              <span style={styles.cardIcon}>💬</span>
              <h3 style={styles.cardTitle}>Communication Style</h3>
            </div>
            <p style={styles.cardText}>
              {brain.communication_style || 'Direct, highly technical, concise, with direct actionable code and no generic filler.'}
            </p>
          </div>

          {/* Ambitions Card */}
          <div style={{ ...styles.card, gridColumn: 'span 2' }}>
            <div style={styles.cardHeader}>
              <span style={styles.cardIcon}>🚀</span>
              <h3 style={styles.cardTitle}>Core Ambitions</h3>
            </div>
            <div style={styles.ambitionList}>
              {(brain.ambitions && brain.ambitions.length > 0
                ? brain.ambitions
                : ['Master Full-Stack AI Engineering', 'Build Production-Grade Autonomous Agents', 'Ship Scalable Systems']
              ).map((ambition, idx) => (
                <div key={idx} style={styles.ambitionItem}>
                  <span style={styles.bullet}>✦</span>
                  <span style={styles.ambitionText}>{ambition}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

const styles: Record<string, React.CSSProperties> = {
  container: {
    padding: '32px',
    overflowY: 'auto',
    flex: 1,
    height: '100%',
    backgroundColor: '#0a0d14',
  },
  header: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '28px',
  },
  title: {
    fontSize: '24px',
    fontWeight: '700',
    color: '#f9fafb',
    margin: '0 0 6px 0',
  },
  subtitle: {
    fontSize: '14px',
    color: '#94a3b8',
    margin: 0,
    maxWidth: '650px',
    lineHeight: 1.5,
  },
  refreshBtn: {
    backgroundColor: '#1f2937',
    border: '1px solid rgba(255, 255, 255, 0.1)',
    color: '#e2e8f0',
    padding: '8px 14px',
    borderRadius: '8px',
    fontSize: '13px',
    cursor: 'pointer',
  },
  emptyState: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '10px',
    padding: '36px',
    textAlign: 'center',
    color: '#94a3b8',
    fontSize: '14px',
  },
  grid: {
    display: 'grid',
    gridTemplateColumns: 'repeat(2, 1fr)',
    gap: '20px',
  },
  card: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '14px',
    padding: '24px',
  },
  cardHeader: {
    display: 'flex',
    alignItems: 'center',
    gap: '10px',
    marginBottom: '16px',
  },
  cardIcon: {
    fontSize: '20px',
  },
  cardTitle: {
    fontSize: '16px',
    fontWeight: '600',
    color: '#f9fafb',
    margin: 0,
  },
  infoRow: {
    display: 'flex',
    alignItems: 'center',
    marginBottom: '12px',
    fontSize: '13px',
  },
  infoLabel: {
    color: '#94a3b8',
    width: '130px',
  },
  infoValue: {
    color: '#f9fafb',
    fontWeight: '500',
  },
  tagWrap: {
    display: 'flex',
    flexWrap: 'wrap',
    gap: '6px',
  },
  interestTag: {
    fontSize: '11px',
    padding: '3px 8px',
    backgroundColor: 'rgba(139, 92, 246, 0.15)',
    color: '#c084fc',
    borderRadius: '4px',
  },
  highlightText: {
    fontSize: '15px',
    fontWeight: '500',
    color: '#38bdf8',
    lineHeight: 1.6,
    margin: 0,
  },
  cardText: {
    fontSize: '14px',
    color: '#cbd5e1',
    lineHeight: 1.6,
    margin: 0,
  },
  ambitionList: {
    display: 'flex',
    flexDirection: 'column',
    gap: '10px',
  },
  ambitionItem: {
    display: 'flex',
    alignItems: 'center',
    gap: '10px',
  },
  bullet: {
    color: '#a855f7',
    fontSize: '14px',
  },
  ambitionText: {
    fontSize: '14px',
    color: '#f9fafb',
  },
};

