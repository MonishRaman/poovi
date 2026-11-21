import React, { useState, useEffect } from 'react';
import { memoryApi, type Memory } from '../../services/api';

export default function MemoryView() {
  const [memories, setMemories] = useState<Memory[]>([]);
  const [loading, setLoading] = useState(true);

  // Add memory state
  const [content, setContent] = useState('');
  const [category, setCategory] = useState('preference');
  const [importance, setImportance] = useState(3);
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    loadMemories();
  }, []);

  const loadMemories = async () => {
    try {
      setLoading(true);
      const list = await memoryApi.list();
      setMemories(list);
    } catch (err) {
      console.error('Failed to load memories:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleAddMemory = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!content.trim()) return;

    setSubmitting(true);
    try {
      await memoryApi.create({
        content: content.trim(),
        category,
        importance,
      });
      setContent('');
      await loadMemories();
    } catch (err: any) {
      alert(`Failed to save memory: ${err.message}`);
    } finally {
      setSubmitting(false);
    }
  };

  const handleDelete = async (id: string) => {
    if (!window.confirm('Delete this memory?')) return;
    try {
      await memoryApi.delete(id);
      await loadMemories();
    } catch (err: any) {
      alert(`Delete failed: ${err.message}`);
    }
  };

  return (
    <div style={styles.container}>
      <div style={styles.header}>
        <div>
          <h1 style={styles.title}>Persistent Memory Engine</h1>
          <p style={styles.subtitle}>
            Poovi extracts and maintains facts, user preferences, and working principles across
            conversations.
          </p>
        </div>
      </div>

      {/* Add Memory Card */}
      <div style={styles.addCard}>
        <h3 style={styles.addTitle}>Teach Poovi a Fact or Preference</h3>
        <form onSubmit={handleAddMemory} style={styles.form}>
          <input
            type="text"
            placeholder="e.g. 'I prefer concise code explanations without pleasantries' or 'I am preparing for Backend System Design'"
            value={content}
            onChange={(e) => setContent(e.target.value)}
            style={styles.input}
            required
          />

          <div style={styles.optionsRow}>
            <div style={styles.optGroup}>
              <label style={styles.optLabel}>Category:</label>
              <select
                value={category}
                onChange={(e) => setCategory(e.target.value)}
                style={styles.select}
              >
                <option value="preference">User Preference</option>
                <option value="fact">Personal Fact</option>
                <option value="professional">Professional / Work</option>
                <option value="learning">Learning Goal</option>
              </select>
            </div>

            <div style={styles.optGroup}>
              <label style={styles.optLabel}>Importance (1-5):</label>
              <select
                value={importance}
                onChange={(e) => setImportance(Number(e.target.value))}
                style={styles.select}
              >
                <option value={1}>1 - Low</option>
                <option value={2}>2 - Minor</option>
                <option value={3}>3 - Normal</option>
                <option value={4}>4 - High</option>
                <option value={5}>5 - Critical</option>
              </select>
            </div>

            <button
              type="submit"
              disabled={submitting || !content.trim()}
              style={{
                ...styles.addBtn,
                opacity: submitting || !content.trim() ? 0.6 : 1,
              }}
            >
              {submitting ? 'Saving...' : 'Save Memory'}
            </button>
          </div>
        </form>
      </div>

      {/* Memories Grid */}
      <div style={styles.section}>
        <h2 style={styles.sectionTitle}>Stored Memories ({memories.length})</h2>

        {loading ? (
          <div style={styles.emptyState}>Loading memories...</div>
        ) : memories.length === 0 ? (
          <div style={styles.emptyState}>
            No persistent memories stored yet. Add one above or let Poovi learn them dynamically
            from conversations!
          </div>
        ) : (
          <div style={styles.grid}>
            {memories.map((mem) => (
              <div key={mem.id} style={styles.memoryCard}>
                <div style={styles.memoryTop}>
                  <span style={styles.categoryBadge}>{mem.category || 'General'}</span>
                  <div style={styles.stars}>
                    {'★'.repeat(mem.importance || 3)}
                    {'☆'.repeat(5 - (mem.importance || 3))}
                  </div>
                </div>

                <p style={styles.memoryText}>"{mem.content}"</p>

                <div style={styles.memoryBottom}>
                  <span style={styles.dateText}>
                    {new Date(mem.created_at).toLocaleDateString([], {
                      month: 'short',
                      day: 'numeric',
                      year: 'numeric',
                    })}
                  </span>
                  <button
                    style={styles.deleteBtn}
                    onClick={() => handleDelete(mem.id)}
                  >
                    Delete
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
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
    marginBottom: '24px',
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
  addCard: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.1)',
    borderRadius: '12px',
    padding: '20px 24px',
    marginBottom: '32px',
  },
  addTitle: {
    fontSize: '15px',
    fontWeight: '600',
    color: '#f9fafb',
    margin: '0 0 12px 0',
  },
  form: {
    display: 'flex',
    flexDirection: 'column',
    gap: '12px',
  },
  input: {
    padding: '11px 14px',
    backgroundColor: '#1e293b',
    border: '1px solid rgba(255, 255, 255, 0.1)',
    borderRadius: '8px',
    color: '#f9fafb',
    fontSize: '14px',
    outline: 'none',
  },
  optionsRow: {
    display: 'flex',
    alignItems: 'center',
    gap: '16px',
    flexWrap: 'wrap',
  },
  optGroup: {
    display: 'flex',
    alignItems: 'center',
    gap: '6px',
  },
  optLabel: {
    fontSize: '12px',
    color: '#cbd5e1',
  },
  select: {
    backgroundColor: '#1e293b',
    border: '1px solid rgba(255, 255, 255, 0.1)',
    borderRadius: '6px',
    color: '#f9fafb',
    padding: '6px 10px',
    fontSize: '13px',
    outline: 'none',
  },
  addBtn: {
    marginLeft: 'auto',
    backgroundColor: '#8b5cf6',
    border: 'none',
    color: '#ffffff',
    padding: '8px 18px',
    borderRadius: '8px',
    fontSize: '13px',
    fontWeight: '600',
    cursor: 'pointer',
  },
  section: {
    marginBottom: '32px',
  },
  sectionTitle: {
    fontSize: '18px',
    fontWeight: '600',
    color: '#f9fafb',
    margin: '0 0 16px 0',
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
    gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))',
    gap: '16px',
  },
  memoryCard: {
    backgroundColor: '#111827',
    border: '1px solid rgba(255, 255, 255, 0.08)',
    borderRadius: '12px',
    padding: '18px',
    display: 'flex',
    flexDirection: 'column',
    justifyContent: 'space-between',
  },
  memoryTop: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: '10px',
  },
  categoryBadge: {
    fontSize: '11px',
    padding: '2px 8px',
    backgroundColor: 'rgba(139, 92, 246, 0.15)',
    color: '#c084fc',
    borderRadius: '4px',
    fontWeight: '500',
  },
  stars: {
    color: '#f59e0b',
    fontSize: '13px',
    letterSpacing: '2px',
  },
  memoryText: {
    fontSize: '14px',
    color: '#e2e8f0',
    lineHeight: 1.5,
    margin: '0 0 14px 0',
  },
  memoryBottom: {
    display: 'flex',
    justifyContent: 'space-between',
    alignItems: 'center',
    borderTop: '1px solid rgba(255, 255, 255, 0.05)',
    paddingTop: '10px',
  },
  dateText: {
    fontSize: '11px',
    color: '#64748b',
  },
  deleteBtn: {
    backgroundColor: 'transparent',
    border: 'none',
    color: '#ef4444',
    fontSize: '12px',
    cursor: 'pointer',
    padding: 0,
  },
};

